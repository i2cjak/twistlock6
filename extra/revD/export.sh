#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
if [[ -n "${BACKPLANE_KICAD_CLI:-}" ]]; then export PATH="$(dirname "$BACKPLANE_KICAD_CLI"):$PATH"; fi
kicad-cli version
for name in tl6d_probe tl6d_coupon; do
  root=boards/$name/$name
  out=mfg/revD/$name
  mkdir -p "$out/plots" "$out/review"
  kicad-cli sch erc --exit-code-violations --severity-error --severity-warning -o "$out/erc.rpt" "$root.kicad_sch"
  kicad-cli pcb drc --exit-code-violations --severity-error --severity-warning --schematic-parity --refill-zones -o "$out/drc.rpt" "$root.kicad_pcb"
  kicad-cli sch export pdf -o "$out/schematic.pdf" "$root.kicad_sch"
  kicad-cli sch export netlist --format kicadxml -o "$out/netlist.xml" "$root.kicad_sch"
  kicad-cli sch export svg -o "$out/review/" "$root.kicad_sch"
  kicad-cli pcb export svg --check-zones --mode-multi --page-size-mode 2 --exclude-drawing-sheet -l F.Cu,B.Cu,F.Mask,B.Mask,F.Silkscreen --common-layers Edge.Cuts -o "$out/review/" "$root.kicad_pcb"
  kicad-cli pcb export gerbers --check-zones --layers F.Cu,B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,Edge.Cuts --subtract-soldermask -o "$out/plots/" "$root.kicad_pcb"
  kicad-cli pcb export drill --format excellon --excellon-units mm --excellon-separate-th --excellon-oval-format route --drill-origin absolute -o "$out/plots/" "$root.kicad_pcb"
  if [[ "$name" == tl6d_probe ]]; then
    kicad-cli sch export bom --fields Reference,Value,MPN,Manufacturer,LCSC,Footprint,QUANTITY --labels Designator,Comment,MPN,Manufacturer,LCSC,Footprint,Qty --group-by MPN,Footprint --exclude-dnp -o "$out/bom.csv" "$root.kicad_sch"
    kicad-cli pcb export pos --format csv --units mm --side both --exclude-dnp -o "$out/positions_raw.csv" "$root.kicad_pcb"
    python3 "${KISTACK_HOME:-$HOME/.backplane-gpui-fresh/home/kistack}/skills/export/scripts/convert_position.py" "$out/positions_raw.csv" "$out/positions.csv"
  fi
done
python3 extra/revD/alternate_cam.py

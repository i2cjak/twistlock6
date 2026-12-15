#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
for n in tl6d_coupon tl6d_probe; do
  for p in Edge_Cuts.gm1 F_Cu.gtl F_Mask.gts F_Silkscreen.gto B_Cu.gbl B_Paste.gbp F_Paste.gtp; do
    f="mfg/revD/$n/plots/$n-$p"
    if grep -Eq 'D0[13][*]|^G36[*]' "$f"; then
      "${PYGERBER:-pygerber}" render raster "$f" -o "mfg/revD/$n/review/$n-$p.png" -d 70
    fi
  done
done

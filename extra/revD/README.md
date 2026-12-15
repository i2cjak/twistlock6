# TwistLock 6 · Rev D

A six-contact SWD probe with two stock alignment pins and a spring-loaded quarter-turn latch. Align the big pin, press, turn 90° and release. The T-bar catches the underside of the board.

[27-second demo](video/twistlock6.mp4) · [Captions](video/twistlock6.srt) · [Illustrated review](TL6D-review.pdf) · [Fit calculations and assembly](validation.md) · [BOM](parts.csv)

![Exploded view and sections](views/01-overview.png)

## Prototype status

KiCad passed ERC and DRC for both boards. Forty CAD inspections covered assembly, both jigs, reverse insertion and stop engagement. **Physical qualification remains open.** Get fab acceptance for the narrow webs, measure the stock pins and match the finished holes before committing to a batch. No manufacturing order is included.

- Open [the coupon](../../boards/tl6d_coupon/tl6d_coupon.kicad_pro) or [the probe](../../boards/tl6d_probe/tl6d_probe.kicad_pro) in a compatible KiCad 10.99 build. Preserve the project tables, the shared TwistLock library folder and the relative model paths. Use the TL6_Target symbol with the TL6D_Target footprint. Enable DNP model display for the removable probe.
- Open [the assembly](../../mech/d_assembly.sc) in SolidCraft or use [STEP](../../mech/d_assembly.step). The locked assembly follows boardT. [Exploded](../../mech/d_exploded.step), [solder nest](../../mech/d_solder_setup.step) and [bonding fixture](../../mech/d_bond_setup.step) are separate views.
- [Manufacturing outputs](../../mfg/revD) include board plots, drills, reports and [the CNC list](../../mfg/revD/CNC.csv). Use only one coupon CAM set. The separate GM1 archive is an alternate representation of the same slot.
- From the repo root run `python3 extra/revD/check.py` to check saved data. With SolidCraft CLI 0.64 on PATH, `python3 extra/revD/inspect_fit.py` repeats the interference sweep. After edits rerun all checks.

![Same-scale footprint comparison](views/02-footprints.png)

![CNC fixtures](views/03-fixtures.png)

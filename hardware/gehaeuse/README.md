**🇬🇧 English** · [🇩🇪 Deutsch](README.de.md)

# Enclosures for AstroOyInk (3D printing)

Two enclosures for the same electronics — parametric in OpenSCAD, ready-made STLs
are in [`stl/`](stl/). Both work **without glue**: snap-fit latches,
hold-down ribs, press fits and screws.

> **Note:** The cross-section drawings and the drilling template are labeled
> in German. File names and OpenSCAD parameters
> are German as well (`tisch` = desk, `wand` = wall, `sockel` = base,
> `boden` = base plate, `rahmen` = frame, `deckel` = back cover).

> **Status:** The desk enclosure has been printed in its current, compact version
> and tested in use — it works. (In the first test print the BME chamber still
> hit the centering rim of the base plate, see
> [Collision check](#collision-check).) For the wall enclosure, the frame fit after
> the first print; the back cover has been reworked (charging electronics moved to
> the left, lower BME chamber with a cable pass-through, USB-C wall recessed) — this
> also means the frame has to be reprinted (USB opening in a new position).
> Adjust the fits via `tol` in `common.scad` if needed.

## Desk enclosure

![Desk enclosure](../../docs/images/gehaeuse_tisch_hero_en.png)

A flat base holding all the electronics. The glass panel only sits in a slot at
the bottom, tilted back by **15°**; everything above is free. The slot is exactly
as deep as the inactive bottom border of the panel (9.3 mm) — only the active
area remains visible.

![Cross-section of the desk enclosure](../../docs/images/gehaeuse_tisch_schnitt.svg)

| | |
|---|---|
| Outer dimensions | 184 × 68 × 21.4 mm (without display) |
| Printed parts | `tisch_sockel.stl` (top face on the bed), `tisch_boden.stl` (flat) |
| Connector | 1 × USB-C (charging) at the back |
| BME280 | separate chamber at the back right, vents in the back wall, right side wall and bottom |
| Label | underside of the base plate, engraved 0.6 mm deep: project name, version (`version` in `gehaeuse_tisch.scad`), author, community, license |

## Wall enclosure

![Wall enclosure](../../docs/images/gehaeuse_wand_hero_en.png)

Flat like a picture frame. The glass rests against the 2 mm bezel at the front, ribs
on the back cover press on the inactive border from behind. All the electronics
sit on the back cover.

![Cross-section of the wall enclosure](../../docs/images/gehaeuse_wand_schnitt.svg)

| | |
|---|---|
| Outer dimensions | 180.8 × 133.8 × 23.5 mm |
| Printed parts | `wand_rahmen.stl` (visible side on the bed), `wand_deckel.stl` (outer side on the bed; the BME chamber and TC4056 pocket are then on the right, on the left after flipping it over) |
| Connector | 1 × USB-C (charging) on the bottom edge, left (frame seen from the back); wall in front of the socket thinned to 1 mm from the outside |
| Mounting | 2 keyhole slots, 100 mm apart, 15 mm below the top edge (screw head ≤ 9 mm) |
| Test pieces | `probe_wand_rahmen.stl` + `probe_wand_deckel.stl` — bottom-left corner (75 × 45 mm: BME chamber, TC4056 pocket, buck, USB-C), same print orientation (on the cover piece the corner lies on the right, inner side up), approx. 1 h instead of 8 h |
| Drilling template | [`bohrschablone_wand.pdf`](bohrschablone_wand.pdf) — A4, print at 100 %, measure the reference line |
| BME280 | separate chamber at the bottom left, 5 vents at the bottom, 3 on the left side, cable pass-through towards the ESP32 |
| Charging electronics | on the left, on the ESP side: TC4056 in a pocket with an end stop to the right of the BME chamber, buck above it |

## Parts list

| Part | Desk | Wall | Note |
|---|---|---|---|
| M3 × 8 countersunk, self-tapping | 4 | 4 | base plate or back cover |
| M2.5 × 6, self-tapping | 4 | 4 | FPC adapter board |
| FPC extension, 24-pin + flat ribbon cable | 1 | 1 | adapter 32 × 18 mm, cable 100–200 mm |
| Rubber feet Ø 10 mm | 4 | – | in the recesses of the base plate |

Electronics as in the [wiring diagram](../../docs/images/wiring-diagram.svg): Waveshare ESP32
e-Paper Driver Board Rev 3, Waveshare 7.5″ V3 (B/W/R), LiPo EEMB LP104567,
TC4056 USB-C, TPS62827 buck, BME280.

### Measured dimensions (`common.scad`)

| Component | Size | Notes |
|---|---|---|
| Driver Board Rev 3 | 48.3 × 29.5, 14 high | pin headers protrude 9 mm downwards (left in place), USB-C centered on the short side |
| Panel flex cable | 15 wide, 25 long | centered |
| FPC adapter | 32 × 18 × 4 | holes Ø 3, spacing 25 × 11 |
| LiPo | 68 × 46 × 10 | JST cable on the short side |
| TC4056 | 30 × 12, USB-C 4 high | pads opposite the socket |
| Buck | 10 × 12 × 3 | soldered directly |
| BME280 | 13 × 11 | 4 pins on the short side |

## Printing

- PETG or PLA, 0.2 mm layer height, 3 walls, 20 % infill.
- No supports needed. The desk base is printed with its top face on the bed, so
  the slot faces down — the lead-in chamfer ensures a clean edge.
- All parts fit on a 250 × 210 mm bed.

## Assembly

**Desk**
1. Place the electronics on the base plate: battery on the left into the recess, click
   the TC4056 and buck into their snap frames, driver board at the front right onto the
   standoffs, screw the FPC adapter in the middle with 4 × M2.5, plug the BME280 into the
   holder in the back-right chamber (the chamber walls are part of the base plate,
   the sensor wires run through the bottom of the left chamber wall).
2. Connect the ribbon cable from the adapter to the board, fold the excess flat between adapter and board.
3. Put the base on, route the panel flex cable through the slot opening to the adapter
   and plug it in, screw the base plate on from below with 4 × M3.
4. Stand the glass in the slot — it rests on the two supports next to the cable.

**Wall**
1. Place the glass face down into the frame, flex cable pointing down.
2. Place the electronics on the back cover (cover lying inner side up in front of you, frame
   next to it with its open back facing up): battery on the left into the recess, driver board
   at the top right onto the standoffs, slide the TC4056 socket-first (downwards) into the pocket
   up to the end stop until it clicks in, buck above it into its snap frame,
   FPC adapter with 4 × M2.5, BME280 into the holder of the bottom-right chamber
   (sensor cable through the pass-through at the top left of the chamber wall).
   Plug the panel flex cable into the adapter.
3. Flip the back cover over like a book page and put it on — the BME chamber and USB-C end up
   on the left, right behind the vents and the socket opening — the ribs press the glass
   against the bezel — and screw it down with 4 × M3.
4. Print the [drilling template](bohrschablone_wand.pdf) at actual size, align it with a
   spirit level and drill the two points. Drive in round-head or pan-head screws
   (shank 3.5–4 mm) so that the head sticks out about 3 mm from the wall, hang the device
   with the round openings over the heads and let it slide down.
   Regenerate: `python3 tools/make_bohrschablone.py`.

For flashing via cable, remove the base plate or back cover; for everyday use, OTA is enough.

## Collision check

```bash
hardware/gehaeuse/pruefe_kollision.sh        # desk
hardware/gehaeuse/pruefe_kollision.sh wand   # wall
```

Intersects every pair of printed parts (base/base plate or frame/back cover),
display and electronics with each other (`teil="kollision"` in the respective `.scad`). Pure
surface contacts (board resting on a standoff) are allowed; any real overlapping volume is
reported with its position. Run it after every change to dimensions or component placement,
before printing.

## Customizing and regenerating

The most important parameters are at the top of the `.scad` files, e.g. `neigung`
(tilt, desk), `tol` (fits, `common.scad`), wall thicknesses and the component positions.

```bash
hardware/gehaeuse/export_stl.sh                  # all STLs to hardware/gehaeuse/stl/
python3 tools/make_gehaeuse_mockups.py tisch wand  # hero images and cross-sections
```

Both require OpenSCAD (path via `OPENSCAD`, default: `OpenSCAD-2021.01.app`),
the mockups additionally Python with PIL and numpy.

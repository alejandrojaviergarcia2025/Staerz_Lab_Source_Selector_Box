# Independent pre-print review — Source Selector Box v2, Rev 1.27

Reviewer: independent. Design files were not modified. All scratch work is in `/tmp/review/` (sandbox copy `v2c/`, patched-fix copy `fixtest/`, scripts in `scripts/`).
Coordinates are model coordinates: X width, Y depth (0 = outside of front wall, +Y into the box), Z up from the bed.

## Verdict: **NOT READY**

Five blocking items. Two of them are geometry errors that none of the three automated checks can see: the UVB face plate is cut loose by the wire slots, and the coil rim blocks two tray screws. Both have one-line fixes, and I checked both fixes in a scratch copy. The other three are a thermal decision, a tray print problem, and a 5-minute test that has to happen before printing.

---

## Blocking issues

### B1. M1 (UVB module): the side wire slots cut the face loose, so the M2 screws get only 1.3 mm of plastic
- **What is wrong.** The two side slots (`yb - relief - 1.0` … `+9`, z ≥ 24) start 1 mm *in front of* the cavity. Together they cut the **whole module width** (x = xs ± 19 vs. a block of ± 18).
  - UVB: slots at y = 2.30–11.30. Above z = 24, the face is a free plate **2.3 mm thick**, and only **1.3 mm** behind the 1.0 mm flange pocket. It hangs 27 mm up from a layer line at z = 24.
  - 425: slots at y = 4.41–13.41. The plate is 4.41 mm, with 3.4 mm behind the pocket.
  - This breaks the Rev 1.26 rule "≥ 2.3 mm wall for the M2 screws".
- **Evidence.**
  - `scripts/geo1.py` measured the solid material along all 4 M2 axes, for pitches 8.4 / 9.0 / 9.53 / 9.8: **UVB 1.3 mm, 425 3.4 mm**. `REVIEW_CHECK`/`ASSEMBLY_CHECK` claim 2.2 / 4.2 mm, because they assume solid plastic behind the pocket.
  - EJOT's guideline for screws in thermoplastics is engagement = 2 × d, i.e. **4 mm for M2** ([EJOT PT flyer](https://www.ejot.de/medias/sys_master/Industry_Flyer/Industry_Flyer/h54/h3c/9331729760286/EJOT-PT-Flyer-08.23-en.pdf)).
  - Step 5 says to turn the grub "¼ turn more" after contact. That forces about 0.125 mm of travel, and the whole reaction goes into these 4 screws and the plate, in bending. Estimated root stress: about 0.25 MPa per N for UVB, against 0.06 MPa per N for the 425. So roughly 100 N cracks the UVB plate along the z = 24 layer line, and an M3 grub turned with a 1.5 mm key easily gives that.
  - The same slot section in front of y = 5 sits inside the box-wall window. It opens into the 1 mm window gap. That gap is a light path to the outside (`geo2.py`: open path), and a wire cannot leave the slot there (only 6.3 mm of the 9 mm slot is usable on the UVB side).
- **Smallest fix** (verified in `/tmp/review/fixtest`): change one line in `make_led_module`:
  `ys0_ = max(yb - relief - 1.0, T + 0.5)` and cut the slot from `ys0_` to `ys0_ + WIRE_SIDE_W`.
  - Result: 2.3 mm behind the pocket on UVB (M2 × 4 bite 2.25 mm) and 4.4 mm on 425 (M2 × 6 bite 4.25 mm).
  - The side walls now tie the face to the block up to y = 5.5.
  - `verify_fit` still shows 0 unexpected clashes, and `assembly_check` geometry rows are all OK.
  - Also change step 5 to "until it touches, then stop" (see S4).

### B2. A1 + A6: two of the three tray screws cannot be fitted, because the head and the hex key hit the coil rim
- **What is wrong.** `COIL_POSTS` uses r = COIL_OD/2 + 4, multiplied by 0.7 in x and in y. That puts posts 1 and 3, at (21.2, 110.2) and (21.2, 185.8), **53.46 mm** from the coil centre, but the rim wall reaches r = 50–53.0. An M3 socket head (Ø5.5 × 3, [McMaster 91292A112](https://www.mcmaster.com/product/91292A112/)) covers r = 50.7–56.2.
- **Evidence.** `scripts/tray_screws.py` found the head overlaps the tray rim by **24.8 mm³** at each of the two posts. The vertical path of a 2.5 mm hex key is blocked by **9.3 mm³** at each. Post 2 is clear. `review_check` tests only a Ø2.4 rod through the hole, never the head or the tool.
- **Smallest fix.** In `COIL_POSTS` use `r = COIL_OD / 2 + 9`. The posts move to (17.7, 106.7), (100.3, 104.0) and (17.7, 189.3), all still off the driver board. Head and key overlap become 0, and the existing checks still pass (verified). The posts are part of **A1**, so this must be fixed before the box is printed.

### B3. Thermal: printed pushers are not acceptable for either LED at the guide currents
- **425 nm at 0.665 A.**
  - Heat ≈ 0.665 A × ~3.3 V × ~0.7 ≈ 1.5 W. A similar 425 nm emitter, the Lumileds LHUV-0425, is Vf 3 V typ, 1 A max, 700 mW optical ([DigiKey](https://azcus.digikey.com/en/products/detail/lumileds/LHUV-0425-A070/8510223)).
  - With the finned PETG pusher (k ≈ 0.2 W/m·K), my 1-D estimate (`scripts/thermal.py`) is about 80 K/W, so the board runs about **+120 K above box air**. It will fail.
  - With the 25 × 25 × 10 aluminium sink: 21.3 °C/W in free air ([CUI HSB24-252510](https://cuidevices.com/product/thermal-management/heat-sinks/bga-heat-sinks/hsb24-252510)), about 30 K/W in the 1 mm-gap cavity. That is about +45 K, so the board is about 75–80 °C in a 30 °C box.
  - That is at or above **PETG HDT 74 °C at 0.45 MPa** ([Prusament PETG TDS](https://cdn.shopify.com/s/files/1/1745/6181/files/prusament-petg-v0-technical-data-sheet.pdf)). The sink rests on the PETG cavity floor and is preloaded by a PETG tab and insert, so expect creep and loss of contact.
- **UVB at 0.145 A (max unpublished).** Comparable parts:
  - 3535 UV LEDs are rated 150 mA max, Vf 6.5 V typ, **Tj max 80 °C**, Rth junction–board 10 K/W ([Bolb S3535 datasheet](https://www.lasercomponents.com/fileadmin/user_upload/home/Datasheets/bolb/s3535-dr100-w270-fl-p30-uvc-led-high-power.pdf)).
  - The Luminus XBT-3535 308 nm "Mini" is rated 150 mA ([Mouser](https://www.mouser.in/new/luminus-devices/luminus-xbt-3535-uvb-uvc-leds)).
  - So expect ≈ 0.94 W, nearly all of it heat. The PETG pusher gives about **+130 K**, far past Tj max.
- **The guide has lost the earlier limit.** The project's own handoff note (`claude/source-box-v2-so2-no2-h2o-handoff.md`, print-plates entry) limited plastic pushers to **UVB ≤ 100 mA, 425 ≤ 350 mA, ASA preferred**. The current guide no longer says this.
- **Fix.**
  - Make the aluminium sinks **mandatory**, for the 425 and also for the UVB. A 20 × 20 × ≤ 6 mm sink fits: the cavity has 7.0 mm behind the UVB board.
  - Print M1/M2 in ASA (Prusa: no deformation up to about 93 °C, [Prusa blog](https://blog.prusa3d.com/asa-prusament-is-here-learn-everything-about-the-successor-to-abs_30919/)).
  - Run the UVB at ≤ 0.10 A until a thermocouple on the board edge shows < 55 °C at steady state.
- **Check the grub interface on any finned sink.** The grub sits on the axis, so it lands on a fin tip (odd fin count) or in a fin gap (even count or pin fins).
  - In a gap, an M3 × 10 cannot reach the base: its tip reaches y = 19.2, and the base back face is at about y = 14–15. Pick a sink with a centre fin, or use **M3 × 16** (425) / **M3 × 12** (UVB) through a centre gap ≥ 3.2 mm.
  - The 425 sink plus its tape must be **≤ 10.55 mm** long. The stack has to be held ≥ 0.45 mm back for the dome to clear the face.

### B4. A6 (fiber tray): about 200 mm of hub and rim wall prints in mid-air, and the coil channel has no floor at the back
- **What is wrong.** The rear window (x 35–175, y 152–201) and the hub hole are cut out of the 2 mm plate *under* the hub and rim. Those rings start at z0 + 2. Printed "flat" with no supports, as the guide says, those arcs start 2 mm above the bed with nothing below them. In use, about 115° of the coil channel (between r 42 and r 50) has no floor, so the fiber sags toward the driver.
- **Evidence.**
  - Voxel check (`scripts/tray_float.py`): **598 mm²** of wall at z = 3 has no material at z = 1. That is about 200 mm of 3 mm wall.
  - Down-facing patches 76.8 × 48.4 and 65.8 × 38 mm at z = 2 (`scripts/bridges.py`).
  - `review_check` passed this as "widest bridge 48.4 mm ≤ 52".
- **Smallest fix.** Subtract an annulus, r = 38–54 around `coil_center()`, from the window cut. That keeps a plate ring under both walls and under the channel. Alternatively, start the hub and rim at z0 instead of z0 + 2.

### B5. Test the gold bore with the real probe **before printing**, not before assembly
- **What is wrong.**
  - The project notes record the gold pieces as RF coaxial SMA jacks with the pin removed. They also record "light passes through a square-ish hole" and that the bore is not confirmed ≥ 3.2 mm. Flange thickness and hole pitch were never measured (`SMAF_T` 1.75 is a photo estimate of 1.6–2.5).
  - The SMA905 plug ferrule is **Ø3.167 × 9.855 mm** ([Amphenol 905 via Fiber Optic Center](https://media.focenter.com/CMP1007/files/Amphenol905SMAConnector150um3mmHex_905-150-5079-H_fiberopticcenter.pdf)). It has to slide almost 10 mm into the jack.
  - If it does not, ports 1 and 2 cannot work however well M1/M2 print.
- **Fix (5 minutes).** By hand, screw the Avantes probe fully onto each bare gold piece. It must seat with no force. At the same time, measure the flange thickness and hole pitch, which set the M2 length and the slot range. Move this step from §5 of the guide to "before printing".

---

## Should fix

1. **The assembly order in PRINT_GUIDE §3 cannot be done as written.**
   - The RS-485 adapter (step 10) sits under the solid part of the tray at x > 175. With the tray fitted it cannot be put in: the partition window 3 is x 135–175, and the driver fills the space under the tray window.
   - The driver's 5 V screw terminal (about x 148–156, y 123–131) and the adapter's green terminal block (y about 104–132) are also under solid tray. All the wiring for steps 10–11 must be done before step 9.
   - The fiber must go through the **closed** 12 × 30 slot while the tray is still in hand, so steps 8 and 9 are one step.
   - Also add:
     - Back the LED grub out until it is inside the tab before lowering the stack. Held 1 mm back, the pusher touches the tab face.
     - Drive the floor screws with the box lying on its front face, so the modules fall forward into their windows.
2. **Module noses overhang 5 mm at 3 mm above the bed** (M1/M2: 36 × 5 mm, M3: 22 × 5 mm; the base starts at y = T = 5 and the nose at y = 0). They print with no support under a 1.0 mm window-bottom clearance, so droop can catch the wall lip. Add a 45° chamfer under the nose, from (y 5, z 9) to (y 0, z 14). It clears the pocket (z ≥ 23.35).
3. **Bridges and window tops.**
   - Real spans in A1: side vents **50 mm**, partition windows **40 mm**, module windows **38 mm**, laser window 24 mm, back exits 20 mm. `review_check` reports a "widest bridge 6.5 mm" because its metric takes the short side.
   - The module window tops are only **1.0 mm** above the nose tops (z 52 vs 51). A sagging 38 mm PETG bridge can block the forward slide. Raise the window top by 1 mm, or chamfer the top-front edge of each nose.
4. **LED preload.** "Then about ¼ turn more" presses the 425 lens against a brass edge. Cree: "Do not push on the lens", and keep to ≤ 600 g shear ([Cree XLamp handling](https://downloads.cree-led.com/files/da/sh/XLamp-XEG-SolderingHandling.pdf)). It also presses the UVB window, and the load ends up in B1. Change it to "turn until it just touches, then stop".
   - The 425 dome cannot self-centre *downward*, because the pusher sits on the floor. If the flange settles low in its 13.3 mm pocket, the dome gets a side load.
5. **Stray light.**
   - Through the 1 mm gap above each nose there is a direct line of sight from the inside of the box to the outside (`geo2.py`, all three ports).
   - There is a one-bounce path from the LED cavity, through the side slot, into the window gap (gone after the B1 fix).
   - The front-bay side vents (4 × 50 × 3.5 mm per side) and the 20 × 18 mm back exits have no baffle. The lid vents are baffled (hood, one bounce).
   - There is no plastic in the UVB optical path (LED → brass bore → ferrule).
   - Fix: black foam or felt tape on the inside, round each nose. Fit SMA dust caps on unused ports.
6. **Port 3 (M3 module).**
   - The adapter has not been bought yet, per the project notes. The Thorlabs ADAFCSMA1 drawing could not be retrieved, because its pages are JavaScript-only. Measure the adapter before printing M3. A square-flange hybrid will not pass the Ø14.6 bore.
   - The grub pushes the body down onto the bottom of the bore, so the SMA axis ends up **1.8 mm (Ø11 body) to 3.3 mm (Ø8 body) below z = 30**.
   - The guide says "4–5 mm of thread sticks out", but the model has 9.4 mm. The nut (Ø7.9) does fit into the Ø14.6 bore, but then it can't be gripped. Ask for ≥ 6 mm.
   - One grub on a round body is the only thing stopping rotation when the probe is screwed on, and rotation twists the pigtail. Put both grubs on the body if it is long enough.
7. **Bed and warping.**
   - A1 and A2 are 210 × 207 mm. On a 250 × 210 bed that leaves 1.5 mm, so there is no room for the brim the guide suggests, or for a skirt.
   - Prusa says ASA prints fine at about 10 × 10 cm and recommends an enclosure for larger parts ([Prusa blog](https://blog.prusa3d.com/asa-prusament-is-here-learn-everything-about-the-successor-to-abs_30919/)).
   - Use PETG on a ≥ 256 mm bed for A1/A2, and ASA for M1/M2 (B3).
8. **Floor screws.**
   - The rear-centre M3 × 8 of M1/M2, and all three on M3, have only 3 mm of thread in the 3 mm base plate. EJOT recommends 2 × d = 6 mm.
   - Their tips stick up **2.2 mm** into the optional LDD-700H / LM317 bays (y = 40 lies inside both bays), which is a risk of tilt or shorts.
   - Use M3 × 6 at those positions, or add 3 mm bosses.
9. **Power and safety.**
   - One CC bench supply is moved by hand between a 0.145 A LED and a 0.665 A LED. The earlier per-LED driver plus selector existed "so the selector can never put the wrong current into the UVB LED" (project notes).
   - At minimum, use different keyed connectors per LED, and connect only with the output **off**, because hot-plugging into a CC supply gives a capacitor discharge spike.
   - 1392 nm is inside the **400–1400 nm retinal-hazard band** ([LBNL](https://ehs.lbl.gov/resource/laser-classification-explanation/)), and it is invisible. Cap port 3, add a laser label, and keep the laser off unless the probe is on port 3. Cap the UVB port the same way.
10. **The tolerance coupon is outdated.** It tests a 13.4 × 1.5 mm pocket and a Ø6.75 barrel hole, and despite its docstring it has no M2 pilots. The real face is a 13.3 × 1.0 mm pocket, a Ø5.58 neck hole, slotted Ø1.6 pilots and a 2.3 mm skin. Update it, or don't rely on it.
11. **The automated reports overstate coverage.**
    - The FIT_REPORT "Designed fits" table is hard-coded and partly stale: Ø16.1 / Ø19.75 seats, 20.6 / 25.6 pockets and a Ø5.2 × 6 socket no longer exist; the LDD bay is 0.65 mm per side, not 0.95; the free thread is 7.2 mm here vs 9.4 mm elsewhere; ASSEMBLY_CHECK says "4 posts" (there are 3).
    - None of the checks covers screw heads or tools, real thread engagement, thermal, true bridge spans, floating walls, light paths, or the assembly order around the tray.
12. **LED leads.**
    - The guide gives no gauge. The model assumes 3 mm OD silicone, which fills the whole UVB solder room (3.04 mm deep, not the "3.8 mm" the guide states).
    - There is no strain relief: a pull on the cable outside goes straight to the solder pads of a pressed LED.
    - Specify 22–24 AWG silicone, ≤ 1.6 mm OD, at the LED, and a zip-tie anchor before each back exit.

## Notes / nice to have

- **Grubs.** An M3 × 10 grub works. The guide's statement that "M3 × 8 is 0.7 mm too short" is wrong: the Ø2.6 dimple only takes the Ø1.4 cup point, not the thread ([ISO 4029 table](https://fasten.it/en/norms/norm/din_en_iso_4029)). An M3 × 8 still reaches, with 0.7 mm standing proud at the back. The 1.5 mm key is correct.
- **Alignment budget** (bore Ø3.2):
  - gold flange in its 13.3 mm pocket: ± 0.35 mm, and it tends to sit low under gravity
  - pusher size and floor: ± 0.1 mm
  - board on pusher, "by eye": ± 0.5 mm
  - LED on board: about ± 0.2 mm (not verified)
  - Worst case ± 1.1 mm, RSS ± 0.65 mm, so expect assembly-to-assembly intensity scatter.
  - Cheap improvements: a 0.5 mm board-centring recess on the pusher face, and a Ø4.8 neck hole (instead of 5.58) so the concentric neck centres the flange (ream to fit).
- **Driver height.** There are 40 mm from the pad top to the tray. Subtract the VHB (about 1 mm), so the guide's "≤ 38 mm" leaves under 1 mm.
- **Driver pads.** If the red plate has screw heads or standoffs under its four corner holes, the 16 × 16 VHB pads (centred on those holes) will land on them. Check the plate before printing.
- **Thin features.**
  - 425 M2 slot inner end to the Ø9 chamber: 0.64 mm. At pitch 8.4 an M2 thread breaks through; at 9.0 it leaves 0.86 mm.
  - Pusher dimple walls: 0.70 mm.
  - Tray slivers of 0.15–0.38 mm at the edges of the gaps and the window (the slicer drops them).
- **Unsupported ledge in A1.** A 184 × 4 mm ledge overhangs at z = 63 behind the partition. It is the old bolted-annex flange band, has no function now, and will droop. It can be deleted.
- **Fiber route.** It is feasible with R ≥ 20 mm: right-hand rim gap → along the tray → down the slot heading forward, so the drop is spread to the cradles → partition window 3. The FC/APC has to pass the closed 12 mm slot.
- **APC to flat SMA.** FC/APC against a flat SMA ferrule in a hybrid sleeve gives a tilted, gapped beam. "APC mates properly only with APC" ([FC connector](https://en.wikipedia.org/wiki/FC_connector)). This is acceptable into a multimode probe, and it also protects the laser from back-reflection.
- **Optional drivers.**
  - The LDD-700H puts out 700 mA ± 4% (not 0.665 A), which is the LED maximum ([Mean Well catalog p.86](https://www.meanwell.com/catalog/led/files/basic-html/page86.html)).
  - The LM317 board's 24 Ω gives 52 mA; 0.145 A needs 8.6 Ω.
  - LM317T RθJA is 80 °C/W ([onsemi](https://www.onsemi.com/pdf/datasheet/lm317t-d.pdf)), so about 0.6 W gives about +50 K.
- **Missing from the guide.** Tools: 2.5 mm hex for the M3 socket heads, 1.5 mm hex, PH0/PH1 for the M2 screws, M3 insert tip, thermocouple. Also VHB size and thickness (15 × 15 mm), thermal tape size per board, wire gauge, and SMA dust caps.
- **USB-RS485 adapter** ("LINGFEI", about 92 × 33 × 20 mm): no datasheet was found, so its size is unverified. There are 6 mm between the USB end and the back wall: fine for a cable-type adapter, not for a plug-type one.

---

## Datasheet table

| Part | Value used in model | Datasheet / catalog value | Source | OK? |
|---|---|---|---|---|
| M3 heat-set insert | hole Ø4.0 × 6.7 deep; insert 5.7 mm | CNC Kitchen M3×5.7: OD 4.6, hole 4.0, min wall 1.6. McMaster 94459A140: installed length 5.7, max hole Ø4, min material 6.5 | [3DJake/CNC Kitchen](https://3djake.com/cnc-kitchen/threaded-inserts-m3-standard), [McMaster](https://www.mcmaster.com/product/94459A140/) | ✔ (boss walls 3.0 mm) |
| M3 × 8 socket head | counterbore Ø6.5 × 3.2 | head Ø5.5 × 3.0, 2.5 mm hex | [McMaster 91292A112](https://www.mcmaster.com/product/91292A112/) | ✔ (0.2 mm recess; bridge sag may eat it) |
| M3 self-tap pilot | Ø2.8 CAD | thread-forming screws: hole 0.7–0.8 × d = 2.1–2.4, engagement 2 × d = 6 mm | [EJOT PT](https://www.ejot.de/medias/sys_master/Industry_Flyer/Industry_Flyer/h54/h3c/9331729760286/EJOT-PT-Flyer-08.23-en.pdf) | ~ (prints about 2.5–2.6, OK for machine screws; rear and laser-module screws only 3 mm engaged) |
| M2 self-tap pilot | Ø1.6 slotted; M2 × 4 (UVB) / × 6 (425) | hole 1.4–1.6, engagement 4 mm | same | ✘ UVB 1.3 mm / ~ 425 3.4 mm (B1) |
| M3 grub (LED ×10, laser ×12) | 1.5 mm key, Ø2.6 × 1.2 dimple | ISO 4029 M3: s 1.5, cup Ø1.4 max, lengths 3–16 | [fasten.it ISO 4029](https://fasten.it/en/norms/norm/din_en_iso_4029), [Accu](https://accu-components.com/us/cup-point-set-screws/5008-SSU-M3-3-A2) | ✔ (×12 reaches bodies Ø8–14; ×10 ✘ on fin-gap heatsinks, B3) |
| SMA905 plug | nut Ø8.5 down to 0.4 mm from the flange; ferrule to the flange back face | knurled nut Ø7.925 × 7.11; ferrule Ø3.167 × 9.855 | [focenter nut](https://focenter.com/amphenol-sma-nickel-plated-brass-knurled-nut-12130), [Amphenol 905](https://media.focenter.com/CMP1007/files/Amphenol905SMAConnector150um3mmHex_905-150-5079-H_fiberopticcenter.pdf) | ✔ nut radius 3.96 < M2-head inner edge about 4.4; no clash. A hex 5/16" nut variant was not verified |
| Gold square-flange jack | 12.8 sq, pocket 13.3; T 1.75; pitch 8.4–9.8 | standard 4-hole SMA flange 12.70 sq; thickness and pitch not retrieved | [Amphenol RF 132146](https://www.amphenolrf.com/132146.html) | ✔ flange; ? thickness / pitch / bore (B5) |
| 14-pin butterfly | 29.97 × 12.7 × 8.17, body 20.8 | drawing values 30 / 26 / 20.8 / 12.7 / 8.9 (labels unreadable) | [nanoplus BTF](https://nanoplus.com/fileadmin/user_upload/Data_sheets/nanoplus_packaging_BTF-PM.pdf) | ✔ (not load-bearing: 25.9 mm free under the tray) |
| Mean Well LDD-700H | bay 21.6 × 33 | 31.8 × 20.3 × 12.2; Vin 9–56 V; 700 mA ± 4% | [Mean Well p.86](https://www.meanwell.com/catalog/led/files/basic-html/page86.html) | ✔ fit (0.65/side); floor screw tip under it (S8) |
| LM317 TO-220 | visual 10 × 4.5 × 15.5; bay 26 × 40 | RθJA 80 °C/W, RθJC 5 °C/W; outline not retrieved | [onsemi LM317T](https://www.onsemi.com/pdf/datasheet/lm317t-d.pdf) | ✔ (24 Ω is the wrong value for 0.145 A) |
| UVB 3535 LED | 0.145 A; package 1.3 mm (visual; position comes from the measured stack) | comparable 3535 UV: 150 mA max, Vf 6.5 V typ, Tj max 80 °C, Rth j-b 10 K/W; height not given | [Bolb](https://www.lasercomponents.com/fileadmin/user_upload/home/Datasheets/bolb/s3535-dr100-w270-fl-p30-uvc-led-high-power.pdf), [Luminus XBT](https://www.mouser.in/new/luminus-devices/luminus-xbt-3535-uvb-uvc-leds) | ✘ thermally (B3); at the class maximum |
| 425 nm LED (LEDGUHON JH-3V14G45-T2B-M425) | 0.665 A; body Ø8 × 2.7, dome Ø5.5, 5.45 mm tall, star Ø19.25 (measured) | datasheet not found. Comparable 425 nm: Vf 3 V, 1 A max, 700 mW | [Lumileds LHUV-0425 @DigiKey](https://azcus.digikey.com/en/products/detail/lumileds/LHUV-0425-A070/8510223) | geometry ✔ (measured); thermal ✘ (B3) |
| SMA905-F → FC-F hybrid | round body Ø11 assumed; bore Ø14.6 | ADAFCSMA1 drawing not retrievable; Amphenol SMA-SMA adapter is 23.5 mm long, 1/4-36 thread | [Thorlabs ADAFCSMA1](https://www.thorlabs.com/item/ADAFCSMA1), [Amphenol 905-120-5000](https://www.mouser.com/catalog/specsheets/Amphenol_905_120_5000_SMA_Standard_Adapter_Coupler.pdf) | ? unverified (S6) |
| FC connector | M8 × 0.75, FC/APC | Ø2.5 ferrule; APC mates properly only with APC; narrow and wide keys | [FC connector](https://en.wikipedia.org/wiki/FC_connector) | ✔ (coupling loss, see Notes) |
| USB–RS485 adapter | 92 × 33 × 20, rails 34 wide | no datasheet found | — | ? unverified |
| 25 × 25 × 10 heatsink | 27-wide cavity, ≤ 10.55 mm long | 25 × 25 × 10, 21.3 °C/W natural convection @ 1 W | [CUI HSB24-252510](https://cuidevices.com/product/thermal-management/heat-sinks/bga-heat-sinks/hsb24-252510) | ✔ fit; ? grub-on-fin (B3) |
| PETG / ASA | "PETG or ASA" | PETG HDT 74 °C @ 0.45 MPa, 68 °C @ 1.8 MPa; ASA no deformation to about 93 °C, warps on large parts | [Prusament PETG](https://cdn.shopify.com/s/files/1/1745/6181/files/prusament-petg-v0-technical-data-sheet.pdf), [Prusa ASA](https://blog.prusa3d.com/asa-prusament-is-here-learn-everything-about-the-successor-to-abs_30919/) | ✘ PETG for M1/M2; ASA for A1 only with an enclosure |

## Checks I ran

| Command (from `/tmp/review`) | Result |
|---|---|
| `cp -r /home/claude/v2 v2c`; patched the absolute paths; `PYTHONPATH=. python3 verify_fit.py / assembly_check.py / review_check.py` | Output identical to the shipped FIT_REPORT / ASSEMBLY_CHECK / REVIEW_CHECK (diff empty) |
| `python3 source_selector_box_v2.py`, `make_print_plates.py`, `make_one_plate.py` (in v2c) + `scripts/stl_compare.py` | All 10 STLs match the model (volume equal, max deviation 0.000 mm). All watertight and consistently wound; 1 body each (plates 2 / 4 bodies, as intended) |
| `scripts/geo1.py` | Material behind the pocket along the M2 axes: UVB 1.3 mm, 425 3.4 mm. UVB face above z = 24 is y 0–2.3 only (B1) |
| `scripts/geo2.py` | Open light paths at all 3 window gaps and through the side slots. Window top 1.0 mm above the noses. Floor-screw engagement 5.2 / 3.0 mm; 2.2 mm tips stand proud |
| `scripts/bridges.py` | Real bridge spans 50 / 40 / 38 mm (A1); 5 mm nose overhangs (modules); 23 mm hood bridge (A2). First-layer areas: A1 42 996, A2 41 236, tray 9 989, plate 6 539, M3 3 357 mm² |
| `scripts/thin.py` | No walls < 1 mm in A1 / A2 / M3 / M1. 425: 0.64 mm (M2 slot to chamber). Pushers 0.70 mm. Tray slivers 0.15–0.38 mm |
| `scripts/tray_float.py`, `tray_slice.py` | 598 mm² of tray wall with nothing below it (B4) |
| `scripts/tray_screws.py` | Posts 1 and 3: head 24.8 mm³ and key 9.3 mm³ inside the rim (B2) |
| `scripts/thermal.py` | Board rise above box air: UVB printed ≈ +130 K; 425 printed ≈ +120 K; 425 aluminium ≈ +46 K (estimates) |
| `fixtest/` (B1 + B2 patches) + `scripts/fixcheck.py`, then `verify_fit` / `assembly_check` / `review_check` | M2 bite 2.3 / 4.4 mm; tray heads and key 0 overlap; 0 unexpected clashes; all assembly sweeps OK |
| `md5sum` before and after on all /home/claude/v2 `.md` / `.stl` / `.step` files | Unchanged |

**Not verified:**
- hybrid adapter body
- USB-RS485 size
- 425 LED datasheet
- UVB LED datasheet (I used comparable parts)
- real gold-bore diameter, flange thickness and hole pitch
- driver height and plate underside
- interlayer strength and coupling efficiency (estimates only)

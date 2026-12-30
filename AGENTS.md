# Kevin

Work directly on `master` in this checkout. Do not create or switch branches or create a second checkout.
Make geometry changes in SolidCraft. Refresh the linked printer assembly, exports, checks and documentation together.

## SolidCraft skills

The seven project skills in [`.agents/skills/`](.agents/skills/) come from
[Tangency Labs’ SolidCraft skills at 4600a93](https://github.com/tangency-labs/solidcraft/tree/4600a93f718c179f54d26b02d50c1ab47f8a4b3b/skills)
under the [MIT license](.agents/LICENSE-MIT). Use modeling or editing together with
checking for CAD work. Mechanisms, sheet metal, plugins and reporting cover their respective tasks.

SolidCraft CLI 0.73.0 returns fewer point IDs for `sketch.slot.overall` than the
upstream reference expects. Read the returned IDs before constraining a slot.

## Design every printed part to print without supports

**No supports, including for fit prints.** This applies to every new or revised Kevin part.
Do not use automatic, manual, painted, tree or built-in breakaway supports.

- Choose a broad, stable bed face before modeling. Work out how each shelf, shoulder,
  opening, fastener seat and nut pocket will start in that orientation. A 45° face
  alone does not make a tall, leaning part a good print.
- If a feature starts in air, fix it in SolidCraft. Reorient the part, use a permanent
  chamfer or gusset, reshape the opening, or split the part at a practical assembly joint.
  Preserve tool access, strength, fit and the finished appearance.
- Slice the actual plate in Bambu Studio with supports off for the plate and every object.
  Inspect the first layer and the extrusion paths wherever new material starts.
  For each bridge, check the span, direction and solid landings at both ends.
  Record the critical layers and spans. A warning-free slice alone is insufficient.
- Keep the part on **HOLD** if it needs supports or the paths are unverified.
  Turning supports off on an existing plate does not fix the geometry.
  Redesign, update the linked assembly and exports, then repeat the review below.

## Before recommending any print

1. Show the owner each finished part installed in the full `cad/kevin-printer.sc` assembly from this checkout.
   Include the whole printer and a clear view of the finished joint, with the final openings, marks and fasteners' seats.
2. Verify the actual print STL against the installed body after the print rotation and translation.
   Check the surfaces, including internal features. Record the STL hash. A part-only preview, volume or box comparison alone is insufficient.
3. Review the support-free Bambu Studio slice as described above, hardware access and assembly order.
   State any missing hardware and unverified fit. Keep the hold if the part is absent from the assembly or the review is incomplete.

Repeat this review whenever geometry changes. A successful calculation or slice does not release a part.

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

## Before recommending any print

1. Show the owner each finished part installed in the full `cad/kevin-printer.sc` assembly from this checkout.
   Include the whole printer and a clear view of the finished joint, with the final openings, marks and fasteners' seats.
2. Verify the actual print STL against the installed body after the print rotation and translation.
   Check the surfaces, including internal features. Record the STL hash. A part-only preview, volume or box comparison alone is insufficient.
3. Review the actual Bambu Studio slice in its intended orientation, including layer support, hardware access and assembly order.
   State any missing hardware and unverified fit. Keep the hold if the part is absent from the assembly or the review is incomplete.

Repeat this review whenever geometry changes. A successful calculation or slice does not release a part.

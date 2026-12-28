// PRINT HOLD. Historical 2026-12-26 snapshot. Use a separate folder for these superseded exports.
// kevin: export the parts drawn for it from the SolidCraft design "kevin" as STLs, each lying on the face it prints on.
// Run inside SolidCraft with the design open: the MCP tool run_script takes this text as it is.
//
// Why this file exists: SolidCraft does not keep print faces when it saves a design unless the app is told to,
// so the faces below are marked again on every run. Each is a point on the face, in the case frame
// (X out from the bed extrusion's side, Y forward from the cross piece, Z up from the extrusions' underside).
//
// OUT must be a folder SolidCraft is allowed to write to. ONLY names the parts wanted; leave it empty for all of them.
const OUT = "/path/to/a/folder/";
const ONLY: string[] = [];
const faces: [string, number[]][] = [
  ["front-case-bottom", [70, 40, 0]],            // floor on the bed
  ["front-case-lid", [30, 50, 60]],              // lid face on the bed
  ["screen-plate", [14.6, 85.75, 62.42]],        // the plate's front face on the bed
  ["rear-case-bottom", [70, -100, 0]],           // floor on the bed
  ["rear-case-lid", [30, -90, 60]],              // lid face on the bed
  ["psu-bracket-front", [-33, 55, 30]],          // rear end on the bed
  ["psu-bracket-rear", [-33, -104, 30]],         // front end on the bed
  ["x-motor-cage-9mm", [108, -95.976, 215]],     // the face the motor bolts to, as Dan's file prints
  ["riser-camera-mount", [130, 0, 150]],         // the face that goes against the Z riser
];
const done: any[] = [];
for (const [part, point] of faces) {
  if (ONLY.length && ONLY.indexOf(part) < 0) continue;
  body.print_face({ body: part, point });
  const r: any = file.export_stl({ path: OUT + "kevin-" + part + ".stl", bodies: [part], lay_on_print_faces: true, flat_faces: "compact", quality: "standard" });
  done.push({ part, bytes: r.bytes });
}
done

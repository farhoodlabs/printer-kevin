// PRINT HOLD. Inspect the saved Kevin assembly in its installed coordinates.
// Use an empty folder outside parts/. Run with Kevin selected in SolidCraft.
// Compare with tools/checks/solidcraft_design.py cad/kevin-printer.sc <folder>.
// For build orientation and hold headers, use tools/verify.py in a fresh directory.
const OUT = "/path/to/a/folder/";
const ONLY: string[] = [];
const bodies = [
  "front-case-base",
  "front-shell",
  "rear-base",
  "rear-shell",
  "screen-plate",
  "psu-bracket-front",
  "psu-bracket-rear",
  "uhp-one-piece-cap",
  "uhp-rear-shell",
  "iec-inlet-panel",
  "x-motor-cage-9mm",
  "x-idler-14mm-9mm",
  "riser-camera-mount",
  "panzer-cover-x1",
  "ov5640-back",
  "kevin-fbs-backplate",
  "kevin-fbs-panel-left",
  "kevin-fbs-panel-right",
  // Assembly-only references for riser_camera_mount.py. The last four are
  // the rail and pivot screws, identified by their checked centres.
  "ov5640-nut-lower", "ov5640-nut-upper", "dj-spool-holder-front-mount",
  "Body1", "Body2", "Body3", "Body4",
];
const done: any[] = [];
for (const part of bodies) {
  if (ONLY.length && ONLY.indexOf(part) < 0) continue;
  const r: any = file.export_stl({
    path: OUT + part + ".stl", bodies: [part], lay_on_print_faces: false,
    chord: 0.004, flat_faces: "compact", curved_faces: "chord",
  });
  done.push({ part, bytes: r.bytes });
}
done

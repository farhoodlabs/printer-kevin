# Kevin’s Y drag chain

> [!CAUTION]
> **PRINT HOLD — ALL PARTS. DO NOT PRINT.** Assembly reference only. Confirm the installed
> hardware, cable routing and travel. [Review register](../README.md)

**HOLD** [`kevin-y-chain.sc`](kevin-y-chain.sc) is a SolidCraft subassembly at Kevin’s
saved bed position. The file contains 30 closed solids with the source geometry embedded.
The ten moving links are the count in the source STEP. Kevin’s count is unconfirmed.

![Carrier between the bed plate and column, seen from behind with the heated bed hidden](installed.png)

## Placement

The full printer links the subassembly at the world origin, with no extra rotation.
The corrected foot sits beside the cast corner in the top slot of the crossmember.
The bed bracket seats under the two Ø3.2 mm holes spaced 11.180 mm apart.
Two M3×12 screws use the existing locknuts. The original M3×8 occurrences at those
holes are hidden in the printer assembly. The two end fittings use the supplied
six M3 inserts and six M3×6 flat heads. The STEP uses simplified fastener shapes.
Confirm the real head seats and insert engagement before relying on this fit.

The saved pose is static. The links have 17 mm pin spacing. Their XY positions were
refitted to the installed anchors, with the bed end square to its three holes.
See [frame coordinates](../../docs/frame-geometry.md#y-drag-chain) and the
[recorded measurements](../../tools/checks/results/2026-12-28-y-chain.txt).

## Findings

| Check | Result in the model |
|---|---|
| UHP-350 brackets | The moving bed bracket comes closest at 39.21 mm to either arm. The links stay at least 41 mm away in X on a simple U path. |
| Cases and screen | The moving bracket clears the lid tops by at least 5.95 mm. At Y185 it is 2.73 mm from the 25° back plate and 7.68 mm from the bezel. The fitting stays over 13 mm and the links over 28 mm from the plate at valid sampled positions. Check loose wires and actual home offset. |
| Rear limit [#65](https://git.farh.net/farhoodlabs/printer-kevin/issues/65) | Assuming the centre is Y90, the rear stop requires 104.14 mm longitudinal separation. Ten links with a straight bed end and 55° maximum turn give at most 97.48 mm. An eleven-link comparison reaches all 192 sampled positions. Confirm the actual count and home offset before changing anything. |
| Rear lid [#66](https://git.farh.net/farhoodlabs/printer-kevin/issues/66) | **Closed as accepted.** The fixed foot blocks a straight lift. Allow for moving it during service to keep the footprint small. The 0.049 mm vertical overlap in CAD is recorded for reference. |

Wire exits, loaded bend, sag and cable slack at both limits remain open. The
[drive belt](../../docs/frame-geometry.md#y-belt-beside-the-psu) and bed accelerometer
lead have separate checks.

## Sources

- Squirrelbrain, [V-Minion Y-axis drag chain, Printables 155232](https://www.printables.com/model/155232-ratrig-v-minion-y-axis-drag-chain-compatible-with/files),
  `V-Minion Y Chain V2 v10.step`. Selected the three-hole open-back carrier, bed bracket and
  hardware. The IGUS alternative and original frame bracket are excluded.
- 6d6178, [Fixed Y chain frame mount, Printables 445573](https://www.printables.com/model/445573-fixed-y-chain-frame-mount-for-squirrelbrain-v-mini/files),
  `y_chain_mount_frame_fix.step`. Replaces the original foot to clear the column corner.

Both sources and this arranged CAD reference carry [CC BY-SA](https://creativecommons.org/licenses/by-sa/4.0/).
The changes are selection, placement, link angles, names and appearance. The original
part shapes are unchanged. The current personal assembly stays private. The [older public assembly](../../cad/) predates this carrier.

# One Dumbbell Circuit

A **browser extension** (Chrome / Edge / Brave, Manifest V3) that turns a 3-round,
7-move single-dumbbell circuit into something you can actually follow mid-set:

- **popup** — the circuit in order, an accordion to expand any move, per-round tick boxes,
  a rest timer (90 s / 2 min) and a "current move" highlight
- **illustrated guide** — a printable poster-style sheet with a start/finish drawing for
  every move, exactly like the reference form guide
- **all state persists** in `chrome.storage.local`, so you can close the popup mid-round

The programme: arms, shoulders and chest with **one 12–15 lb (5–7 kg) dumbbell**,
3 rounds of 7 moves, 45–75 s between moves, 2 min between rounds.

| Round | Reps | Intent |
| --- | --- | --- |
| 1 | 12–20 | build the set, 2–3 reps in the tank |
| 2 | 12–20 | hold the reps, save gas |
| 3 | max | push to technical failure, strict form only |

## Install (unpacked)

1. Open `chrome://extensions` (or `edge://extensions`).
2. Turn on **Developer mode**.
3. **Load unpacked** → select the `extension/` folder.
4. Pin the icon, click it, start training.

Or drag `dist/one-dumbbell-circuit.zip` onto that page to install from the packaged build.

## Develop

Everything is generated from Python + SVG — there are no binary assets to edit except
the rendered icons.

```bash
python3 tools/build_ext.py          # regenerates extension/ (manifest, popup, guide, icons)

# preview the popup in a normal browser tab (chrome.* APIs are shimmed)
python3 tools/dev_preview_server.py  # then open http://localhost:8099/popup.html

# behaviour tests for the popup (19 checks)
npm i jsdom && node tools/test_popup.js
```

| Path | What it is |
| --- | --- |
| `extension/manifest.json` | MV3 manifest (`storage` permission only) |
| `extension/popup.html` / `popup.js` | the popup UI and its logic |
| `extension/guide.html` | the full illustrated poster (opens in a tab) |
| `extension/icons/` | 16/32/48/128 px icons |
| `tools/guide_data.py` | single source of truth for the 7 moves and their copy |
| `tools/circuit_figs.py` | the 7 start/finish SVG figure pairs |
| `tools/figure_lib.py`, `bases.py`, `bases2.py` | mannequin drawing library (front, side, seated, hinge, bench, floor) |
| `tools/build_ext.py` | builds the whole extension |
| `tools/test_popup.js` | jsdom behaviour test |

## Notes

- Only the `storage` permission is requested; no network access, no content scripts,
  no data leaves the browser.
- Form guidance only — not medical advice. Check with a doctor first if you have a heart
  condition, high blood pressure, a joint injury, or a long layoff from training.

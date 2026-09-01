---
description: Copy this repo's Python files into the Ableton install for this Remote Script
---

Push every `.py` file at the root of this repo to the Ableton Live Remote Script install for `Launch_Control_XL_TripleSend`.

**Source:** the project root (current working directory).

**Destination (preferred):** `~/Music/Ableton/User Library/Remote Scripts/Launch_Control_XL_TripleSend/`

Ableton has supported this user-level location since Live 10.1.13. It survives Live
updates; an install inside the `.app` bundle is wiped every time Live updates itself.

**Destination (fallback):** `/Applications/Ableton Live 12 Suite.app/Contents/App-Resources/MIDI Remote Scripts/Launch_Control_XL_TripleSend/`

Use the fallback only if the script fails to appear in Live's Control Surface dropdown
from the User Library, or if the user asks for it.

Steps:

1. Verify `~/Music/Ableton/User Library/` exists. If it doesn't, stop and report — Live's
   User Library has moved or Live has never run on this machine. (Only for the fallback
   path: if the `.app` bundle is missing, stop and report — Ableton may be a different
   edition or major version.)
2. Create the `Launch_Control_XL_TripleSend/` destination directory if it's absent. A
   missing script directory is normal on a new machine or after a Live update — create it
   and carry on, don't treat it as an error.
3. For each `.py` file at the repo root, compute hashes for the source and destination
   copies. List which files differ vs are already in sync.
4. Copy every `.py` file at the repo root into the destination with `cp`. Do **not** copy
   `__pycache__/`, `.git/`, `.gitignore`, `.claude/`, `README.md`, or any non-`.py` file.
5. Re-verify hashes after the copy and confirm every file matches.
6. Remind the user to fully quit Ableton Live (⌘Q) and relaunch — Ableton only loads
   Remote Scripts at app start, so a project reload alone won't pick up the new code.
7. If this was a first install on this machine (step 2 created the directory), also remind
   the user to select the script in Live: Preferences → Link/Tempo/MIDI → Control Surface
   → `Launch_Control_XL_TripleSend`, with Input and Output both set to `Launch Control XL`.
   Copying the files alone does nothing until that dropdown is pointed at this script
   instead of the stock `Launch_Control_XL`.

Keep output terse: a short list of files copied + any that already matched + the restart
reminder. No long preamble.

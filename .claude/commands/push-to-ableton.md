---
description: Copy this repo's Python files into the Ableton install for this Remote Script
---

Push every `.py` file at the root of this repo to the Ableton Live 12 MIDI Remote Scripts install for `Launch_Control_XL_TripleSend`.

**Source:** the project root (current working directory).
**Destination:** `/Applications/Ableton Live 12 Suite.app/Contents/App-Resources/MIDI Remote Scripts/Launch_Control_XL_TripleSend/`

Steps:

1. Verify the destination directory exists. If it doesn't, stop and report the path — Ableton may have been updated to a different version (Standard/Intro instead of Suite, or a major-version bump like Live 13).
2. For each `.py` file at the repo root, compute hashes for the source and destination copies. List which files differ vs are already in sync.
3. Copy every `.py` file at the repo root into the destination with `cp`. Do **not** copy `__pycache__/`, `.git/`, `.gitignore`, `.claude/`, `README.md`, or any non-`.py` file.
4. Re-verify hashes after the copy and confirm every file matches.
5. Remind the user to fully quit Ableton Live (⌘Q) and relaunch — Ableton only loads Remote Scripts at app start, so a project reload alone won't pick up the new code.

Keep output terse: a short list of files copied + any that already matched + the restart reminder. No long preamble.

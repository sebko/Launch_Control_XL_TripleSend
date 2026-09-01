# Launch Control XL TripleSend

Fork of the [Ableton Live 12 MIDI Remote Scripts](https://github.com/gluon/AbletonLive12_MIDIRemoteScripts) community repo.

**Modification:** All three encoder rows control Sends A, B, and C (instead of the default pan/device mode).

## Setup on a new machine

1. Copy the root `.py` files into Live's user Remote Scripts folder:

   ```
   ~/Music/Ableton/User Library/Remote Scripts/Launch_Control_XL_TripleSend/
   ```

   The `/push-to-ableton` slash command does this and verifies the hashes.

2. Fully quit Ableton Live (⌘Q) and relaunch — Remote Scripts are only loaded at app start.

3. Preferences → Link/Tempo/MIDI → Control Surface → `Launch_Control_XL_TripleSend`,
   with Input and Output both set to `Launch Control XL`.

Step 3 is what actually switches the hardware over; without it Live keeps using the stock
`Launch_Control_XL` script. The User Library location is used in preference to the one
inside `Ableton Live 12 Suite.app`, which Live wipes on every update.

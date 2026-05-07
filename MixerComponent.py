# Community source from https://github.com/gluon/AbletonLive12_MIDIRemoteScripts
from __future__ import absolute_import, print_function, unicode_literals
from builtins import range
from future.moves.itertools import zip_longest
from _Framework.ChannelStripComponent import ChannelStripComponent as ChannelStripComponentBase
from _Framework.Control import ButtonControl, control_list
from _Framework.MixerComponent import MixerComponent as MixerComponentBase


class ChannelStripComponent(ChannelStripComponentBase):
    send_lights = control_list(ButtonControl,
        control_count=3,
        color="Mixer.Sends",
        disabled_color="Mixer.NoTrack")

    def set_track(self, track):
        super(ChannelStripComponent, self).set_track(track)
        for light in self.send_lights:
            light.enabled = bool(track)


class MixerComponent(MixerComponentBase):

    def _create_strip(self):
        return ChannelStripComponent()

    def set_send_controls(self, controls):
        self._send_controls = controls
        for index, channel_strip in enumerate(self._channel_strips):
            send_controls = [controls.get_button(index, i) for i in range(3)] if controls else [None]
            channel_strip.set_send_controls(send_controls)

    def set_send_lights(self, lights):
        for index, channel_strip in enumerate(self._channel_strips):
            elements = None
            if lights is not None:
                lights.reset()
                elements = [lights.get_button(index, i) for i in range(3)]
            channel_strip.send_lights.set_control_element(elements)
            # Ensure lights are disabled when no elements
            for light in channel_strip.send_lights:
                light.enabled = elements is not None

    def set_track_select_buttons(self, buttons):
        for strip, button in zip_longest(self._channel_strips, buttons or []):
            if button:
                button.set_on_off_values("Mixer.TrackSelected", "Mixer.TrackUnselected")
            strip.set_select_button(button)

    def set_solo_buttons(self, buttons):
        for strip, button in zip_longest(self._channel_strips, buttons or []):
            if button:
                button.set_on_off_values("Mixer.SoloOn", "Mixer.SoloOff")
            strip.set_solo_button(button)

    def set_mute_buttons(self, buttons):
        for strip, button in zip_longest(self._channel_strips, buttons or []):
            if button:
                button.set_on_off_values("Mixer.MuteOn", "Mixer.MuteOff")
            strip.set_mute_button(button)

    def set_arm_buttons(self, buttons):
        for strip, button in zip_longest(self._channel_strips, buttons or []):
            if button:
                button.set_on_off_values("Mixer.ArmSelected", "Mixer.ArmUnselected")
            strip.set_arm_button(button)

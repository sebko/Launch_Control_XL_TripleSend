# Community source from https://github.com/gluon/AbletonLive12_MIDIRemoteScripts
from __future__ import absolute_import, print_function, unicode_literals
from _Framework.ButtonElement import OFF_VALUE, ON_VALUE
from _Framework.ButtonElement import ButtonElement as ButtonElementBase
from .config import DISABLE_LIGHTS


class ButtonElement(ButtonElementBase):
    _on_value = None
    _off_value = None

    def reset(self):
        self._on_value = None
        self._off_value = None
        super(ButtonElement, self).reset()

    def set_on_off_values(self, on_value, off_value):
        self._on_value = on_value
        self._off_value = off_value

    def send_value(self, value, **k):
        if DISABLE_LIGHTS:
            return
        if value is ON_VALUE and self._on_value is not None:
            self._skin[self._on_value].draw(self)
        elif value is OFF_VALUE and self._off_value is not None:
            self._skin[self._off_value].draw(self)
        else:
            super(ButtonElement, self).send_value(value, **k)

    def send_midi(self, midi_event_bytes):
        if DISABLE_LIGHTS:
            return True
        return super(ButtonElement, self).send_midi(midi_event_bytes)

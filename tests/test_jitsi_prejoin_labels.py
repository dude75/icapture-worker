"""Jitsi prejoin label patterns (locale-specific)."""

from app.capture.browser import (
    _RE_JITSI_DISPLAY_NAME,
    _RE_JITSI_JOIN_BTN,
    _RE_JITSI_MIC_LIVE,
    _RE_JITSI_MIC_MUTED,
)


def test_realweb_ru_prejoin_strings() -> None:
    assert _RE_JITSI_JOIN_BTN.search("Присоединиться к встрече")
    assert _RE_JITSI_DISPLAY_NAME.search("Пожалуйста, введите свое имя")
    assert _RE_JITSI_MIC_MUTED.search("Включить микрофон")
    assert _RE_JITSI_MIC_LIVE.search("Выключить микрофон")


def test_default_en_prejoin_strings() -> None:
    assert _RE_JITSI_JOIN_BTN.search("Join meeting")
    assert _RE_JITSI_DISPLAY_NAME.search("Enter your name")
    assert _RE_JITSI_MIC_MUTED.search("Unmute microphone")
    assert _RE_JITSI_MIC_LIVE.search("Mute microphone")
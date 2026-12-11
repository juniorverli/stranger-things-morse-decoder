import sys

import cv2
import pytest

import morse_code
import main as decoder_main
from main import DetectionConfig, MorseCodeDecoder

PRESENT = 5000  # above the pixel threshold: logo visible
ABSENT = 0

EXPECTED_MESSAGE = "sos nerds do brasil o bagulho ta sinistno precisamos de aju"


def feed(frames):
    decoder = MorseCodeDecoder(DetectionConfig())
    for pixel_count in frames:
        decoder.process_frame(pixel_count)
    return decoder


def blink(absent_frames, present_frames=10):
    return [ABSENT] * absent_frames + [PRESENT] * present_frames


def frames_for(text):
    """Build the pixel counts a video would produce for the given text.

    A dot is 2 frames without the logo and a dash is 5. Symbols inside a
    character are separated by 3 frames with the logo, characters by 10 and
    words by 20.
    """
    frames = [PRESENT]
    for char in text:
        if char == " ":
            frames += [PRESENT] * 10
            continue
        symbols = morse_code.MorseCodec.ALPHABET_TO_MORSE[char]
        for index, symbol in enumerate(symbols):
            last = index == len(symbols) - 1
            frames += blink(2 if symbol == "." else 5, 10 if last else 3)
    return frames


def test_short_absence_is_a_dot():
    assert feed([PRESENT] + blink(2)).state.total_morse == "./"


def test_long_absence_is_a_dash():
    assert feed([PRESENT] + blink(5)).state.total_morse == "-/"


def test_one_frame_flicker_is_ignored():
    assert feed([PRESENT] + blink(1)).state.total_morse == ""


def test_long_pause_between_symbols_splits_characters():
    assert feed([PRESENT] + blink(2) + blink(5)).state.total_morse == "./-/"


@pytest.mark.parametrize("text", ["sos", "hello", "sos nerds"])
def test_message_is_decoded_from_synthetic_frames(text):
    # A trailing pause lets the decoder close the last character/word.
    decoder = feed(frames_for(text) + [PRESENT] * 20)
    assert decoder.get_message().strip() == text


def test_long_break_stops_processing():
    decoder = MorseCodeDecoder(DetectionConfig())
    results = [decoder.process_frame(ABSENT) for _ in range(DetectionConfig().frames_break)]
    assert results[:-1] == [True] * (len(results) - 1)
    assert results[-1] is False


def test_headless_run_prints_message_without_opening_a_window(monkeypatch, capsys):
    def fail(*args, **kwargs):
        raise AssertionError("window function called in headless mode")

    for name in ("imshow", "waitKey", "destroyAllWindows"):
        monkeypatch.setattr(cv2, name, fail)
    monkeypatch.setattr(sys, "argv", ["main.py", "--headless"])

    decoder_main.main()

    output = capsys.readouterr().out
    assert "Press 'Q' to quit" not in output
    assert f"Decoded Message: {EXPECTED_MESSAGE}" in output
    assert "Morse Code: .../---/..." in output

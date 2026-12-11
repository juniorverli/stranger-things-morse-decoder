import pytest

import morse_code
from morse_code import MorseCodec


def test_decode_sos():
    assert morse_code.from_morse(".../---/...") == "sos"


def test_decode_word_separator_becomes_space():
    assert morse_code.from_morse(".../---/.../¦/-.-./---/-../.") == "sos code"


def test_decode_digits_and_punctuation():
    assert morse_code.from_morse(".----/..---/...--/.-.-.-") == "123."


def test_decode_empty_string():
    assert morse_code.from_morse("") == ""


def test_decode_ignores_empty_segments():
    assert morse_code.from_morse("/.../---//...") == "sos"


def test_decode_skips_unknown_sequence_in_lenient_mode(capsys):
    assert morse_code.from_morse(".../.-.-.-.-.-/---") == "so"
    assert "could not be translated" in capsys.readouterr().out


def test_decode_unknown_sequence_raises_in_strict_mode():
    with pytest.raises(ValueError, match="Unknown Morse sequence"):
        MorseCodec.decode(".../......./---", strict=True)


def test_encode_known_text():
    assert morse_code.to_morse("sos") == ".../---/..."


def test_encode_is_case_insensitive():
    assert morse_code.to_morse("SOS") == morse_code.to_morse("sos")


def test_encode_empty_string():
    assert morse_code.to_morse("") == ""


def test_encode_skips_unsupported_character(capsys):
    assert morse_code.to_morse("a~b") == ".-/-..."
    assert "not in Morse alphabet" in capsys.readouterr().out


@pytest.mark.parametrize("text", ["hello world", "sos 123", "a.b,c?", "x"])
def test_round_trip(text):
    assert morse_code.from_morse(morse_code.to_morse(text)) == text


def test_every_supported_character_round_trips():
    for char in morse_code.supported_characters():
        assert morse_code.from_morse(morse_code.to_morse(char)) == char


def test_alphabet_has_no_duplicate_codes():
    codes = list(MorseCodec.ALPHABET_TO_MORSE.values())
    assert len(codes) == len(set(codes))


def test_validate_morse():
    assert morse_code.validate_morse(".-/-... ¦")
    assert not morse_code.validate_morse(".-x")

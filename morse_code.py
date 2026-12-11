"""
Morse Code Translator Module
Provides bidirectional translation between text and Morse code
"""

from enum import Enum
from typing import ClassVar


class MorseSymbol(Enum):
    DOT = "."
    DASH = "-"
    CHAR_SEPARATOR = "/"
    WORD_SEPARATOR = "¦"


class MorseCodec:
    
    ALPHABET_TO_MORSE: ClassVar[dict[str, str]] = {
        'a': ".-", 'b': "-...", 'c': "-.-.", 'd': "-..", 'e': ".",
        'f': "..-.", 'g': "--.", 'h': "....", 'i': "..", 'j': ".---",
        'k': "-.-", 'l': ".-..", 'm': "--", 'n': "-.", 'o': "---",
        'p': ".--.", 'q': "--.-", 'r': ".-.", 's': "...", 't': "-",
        'u': "..-", 'v': "...-", 'w': ".--", 'x': "-..-", 'y': "-.--",
        'z': "--..",
        
        '0': "-----", '1': ".----", '2': "..---", '3': "...--", '4': "....-",
        '5': ".....", '6': "-....", '7': "--...", '8': "---..", '9': "----.",
        
        '.': ".-.-.-", ',': "--..--", '?': "..--..", "'": ".----.",
        '!': "-.-.--", '/': "-..-.", '(': "-.--.", ')': "-.--.-",
        '&': ".-...", ':': "---...", ';': "-.-.-.", '=': "-...-",
        '+': ".-.-.", '-': "-....-", '_': "..--.-", '"': ".-..-.",
        '$': "...-..-", '@': ".--.-.",
        
        ' ': MorseSymbol.WORD_SEPARATOR.value
    }
    
    MORSE_TO_ALPHABET: ClassVar[dict[str, str]] = {
        morse: char for char, morse in ALPHABET_TO_MORSE.items()
    }
    
    @classmethod
    def encode(cls, text: str, char_separator: str = "/") -> str:
        """Convert text to Morse code"""
        if not text:
            return ""
        
        text = text.lower()
        morse_chars = []
        
        for char in text:
            if char in cls.ALPHABET_TO_MORSE:
                morse_chars.append(cls.ALPHABET_TO_MORSE[char])
            else:
                print(f"Warning: Character '{char}' not in Morse alphabet")
        
        return char_separator.join(morse_chars)
    
    @classmethod
    def decode(cls, morse_code: str, char_separator: str = "/", strict: bool = False) -> str:
        """Convert Morse code to text"""
        if not morse_code:
            return ""
        
        result = []
        unknown_sequences = []
        morse_chars = morse_code.split(char_separator)
        
        for morse_char in morse_chars:
            if not morse_char:
                continue
            
            if morse_char in cls.MORSE_TO_ALPHABET:
                result.append(cls.MORSE_TO_ALPHABET[morse_char])
            else:
                unknown_sequences.append(morse_char)
                if strict:
                    raise ValueError(f"Unknown Morse sequence: {morse_char}")
                else:
                    print(f"Warning: '{morse_char}' could not be translated")
        
        if unknown_sequences and not strict:
            print(f"Decoding completed with {len(unknown_sequences)} unknown sequence(s)")
        
        return ''.join(result)
    
    @classmethod
    def is_valid_morse(cls, morse_code: str) -> bool:
        valid_chars = {'.', '-', '/', '¦', ' '}
        return all(char in valid_chars for char in morse_code)
    
    @classmethod
    def get_supported_characters(cls) -> str:
        return ''.join(sorted(cls.ALPHABET_TO_MORSE.keys()))


def from_morse(morse_code: str) -> str:
    return MorseCodec.decode(morse_code, char_separator="/", strict=False)


def to_morse(text: str) -> str:
    return MorseCodec.encode(text, char_separator="/")


def validate_morse(morse_code: str) -> bool:
    return MorseCodec.is_valid_morse(morse_code)


def supported_characters() -> str:
    return MorseCodec.get_supported_characters()


if __name__ == "__main__":
    print("Morse Code Translator Demo")
    print("=" * 50)
    
    text = "Hello World 123"
    morse = MorseCodec.encode(text)
    print(f"Original: {text}")
    print(f"Morse: {morse}")
    
    decoded = MorseCodec.decode(morse)
    print(f"Decoded: {decoded}")
    
    sos_morse = ".../---/..."
    sos_text = MorseCodec.decode(sos_morse)
    print(f"\nSOS in Morse: {sos_morse}")
    print(f"SOS decoded: {sos_text.upper()}")
    
    print(f"\nSupported characters: {MorseCodec.get_supported_characters()}")

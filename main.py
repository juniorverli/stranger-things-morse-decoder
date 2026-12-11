"""
Morse Code Decoder for Stranger Things Netflix Logo
Detects and decodes morse code from Netflix logo blinking patterns
"""

import argparse
import json
from dataclasses import dataclass
from pathlib import Path

import cv2
import cvzone
import numpy as np

import morse_code


@dataclass
class MorseState:
    counter: int = 0
    break_counter: int = 0
    appear_counter: int = 0
    is_closed: bool = False
    is_word_pause: bool = False
    is_paused: bool = False
    total_morse: str = ""
    morse_word: str = ""
    morse_char: str = ""


@dataclass
class DetectionConfig:
    logo_width: int = 150
    logo_height: int = 60
    pixel_threshold: int = 3000
    frames_dot: int = 2
    frames_dash: int = 5
    frames_char_pause: int = 9
    frames_word_pause: int = 9
    frames_break: int = 120


class NetflixLogoDetector:
    
    def __init__(self, config_path: str, config: DetectionConfig):
        self.config = config
        self.positions = self._load_config(config_path)
    
    def _load_config(self, path: str):
        with open(Path(path), 'r') as f:
            data = json.load(f)
            self.config.logo_width = data.get('width', self.config.logo_width)
            self.config.logo_height = data.get('height', self.config.logo_height)
            return [tuple(pos) for pos in data['positions']]
    
    def preprocess(self, frame: np.ndarray) -> np.ndarray:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        blur = cv2.GaussianBlur(gray, (3, 3), 1)
        thresh = cv2.adaptiveThreshold(blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                        cv2.THRESH_BINARY_INV, 25, 15)
        median = cv2.medianBlur(thresh, 5)
        kernel = np.ones((3, 3), np.uint8)
        return cv2.dilate(median, kernel, iterations=1)
    
    def detect(self, processed: np.ndarray, display: np.ndarray) -> int:
        pixel_count = 0
        
        for x, y in self.positions:
            crop = processed[y:y + self.config.logo_height, x:x + self.config.logo_width]
            pixel_count = cv2.countNonZero(crop)
            
            is_present = pixel_count > self.config.pixel_threshold
            color = (0, 255, 0) if is_present else (0, 0, 255)
            
            cv2.rectangle(display, (x, y), 
                         (x + self.config.logo_width, y + self.config.logo_height), 
                         color, 1)
            cvzone.putTextRect(display, str(pixel_count), 
                              (x, y + self.config.logo_height - 10),
                              scale=1, thickness=1, offset=0)
        
        return pixel_count


class MorseCodeDecoder:
    
    def __init__(self, config: DetectionConfig):
        self.config = config
        self.state = MorseState()
    
    def process_frame(self, pixel_count: int) -> bool:
        if pixel_count < self.config.pixel_threshold:
            return self._logo_absent()
        return self._logo_present()
    
    def _logo_absent(self) -> bool:
        self.state.counter += 1
        self.state.break_counter += 1
        
        if self.state.counter >= self.config.frames_dot:
            self.state.is_closed = True
        
        if not self.state.is_paused:
            self.state.morse_char = ""
        
        return self.state.break_counter < self.config.frames_break
    
    def _logo_present(self) -> bool:
        if self.state.break_counter < self.config.frames_break:
            self.state.break_counter = 0
            self.state.appear_counter += 1
        
        if self.state.counter >= self.config.frames_dash:
            self._add_symbol("-")
        elif self.state.is_closed:
            self._add_symbol(".")
        elif self.state.is_paused and self.state.appear_counter >= self.config.frames_char_pause:
            self._add_char_separator()
        elif self.state.is_word_pause and self.state.appear_counter >= self.config.frames_word_pause:
            self._add_word_separator()
        
        return True
    
    def _add_symbol(self, symbol: str):
        self.state.morse_word += symbol
        self.state.total_morse += symbol
        self.state.morse_char += symbol
        self.state.counter = 0 if symbol == "-" else 1
        self.state.is_closed = False
        self.state.is_paused = True
        self.state.appear_counter = 0
    
    def _add_char_separator(self):
        self.state.morse_word += "/"
        self.state.total_morse += "/"
        self.state.morse_char = "/"
        self.state.is_paused = False
        self.state.is_word_pause = True
        self.state.is_closed = False
        self.state.appear_counter = 0
        self.state.morse_word = ""
    
    def _add_word_separator(self):
        self.state.total_morse += "¦/"
        self.state.morse_char = ""
        self.state.is_word_pause = False
        self.state.is_closed = False
        self.state.appear_counter = 0
    
    def get_message(self) -> str:
        return morse_code.from_morse(self.state.total_morse)


def annotate_frame(frame: np.ndarray, morse_char: str, pixel_count: int, message: str):
    cv2.putText(frame, f"Morse Code: {morse_char}", (10, 30), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    cv2.putText(frame, f"Netflix Logo: {pixel_count:.2f}", (600, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    cv2.putText(frame, f"Message: {message}", (10, 100),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)


def parse_args():
    parser = argparse.ArgumentParser(description="Decode the Morse code in the Stranger Things trailer.")
    parser.add_argument("--headless", action="store_true",
                        help="do not open a window; print the decoded message to stdout when done")
    return parser.parse_args()


def main():
    args = parse_args()
    config = DetectionConfig()
    detector = NetflixLogoDetector('NetflixLogoPos.json', config)
    decoder = MorseCodeDecoder(config)
    
    cap = cv2.VideoCapture('assets/StrangerThings4.mp4')
    if not cap.isOpened():
        raise OSError("Cannot open video file")
    
    print("\nStarting Morse Code Decoder...")
    if not args.headless:
        print("Press 'Q' to quit\n")
    
    while True:
        if cap.get(cv2.CAP_PROP_POS_FRAMES) == cap.get(cv2.CAP_PROP_FRAME_COUNT):
            cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        
        success, frame = cap.read()
        if not success:
            break
        
        processed = detector.preprocess(frame)
        pixel_count = detector.detect(processed, frame)
        
        if not decoder.process_frame(pixel_count):
            break
        
        if args.headless:
            continue
        
        if pixel_count >= config.pixel_threshold:
            annotate_frame(frame, decoder.state.morse_char, 
                          pixel_count, decoder.get_message())
        
        cv2.imshow('Morse Code Decoder', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    if not args.headless:
        cv2.destroyAllWindows()
    
    print(f"\nMorse Code: {decoder.state.total_morse}")
    print(f"Decoded Message: {decoder.get_message()}\n")


if __name__ == "__main__":
    main()
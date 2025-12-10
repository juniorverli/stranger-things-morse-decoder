# Morse Code Decoder - Stranger Things Trailer

This project was created to detect and decode the morse code message hidden in one of the Stranger Things Season 4 trailers. The Python script uses **computer vision** techniques to analyze the **Netflix logo**, detecting when it disappears and reappears to decode the morse pattern.

<p align="left">
  <img src="https://github.com/juniorverli/machinelearning/blob/main/assets/morseCode_StrangerThingsTrailer.gif" width="601" height="342">
</p>

## Features

- Real-time Netflix logo detection using OpenCV
- Morse code pattern recognition from blinking logo

## Technologies

- **OpenCV** - Computer vision and image processing
- **NumPy** - Numerical computing
- **CVZone** - Computer vision utilities
- **Poetry** - Dependency management

## Installation

This project uses Poetry for dependency management. Make sure you have Python 3.9+ installed.

1. Clone the repository:
```bash
git clone https://github.com/juniorverli/stranger-things-morse-decoder
cd morseCode_StrangerThingsTrailer
```

2. Install Poetry (if not already installed):
```bash
curl -sSL https://install.python-poetry.org | python3 -
```

3. Install dependencies:
```bash
poetry install
```

4. Activate the virtual environment:
```bash
poetry shell
```

## Usage

### 1. Run the Decoder

Execute the morse code decoder:
```bash
poetry run python main.py
```

**Controls:**
- **Q**: Quit decoder

The decoded message will be displayed in real-time and printed to console when complete.

## How It Works

1. **Frame Processing**: Each video frame is converted to grayscale, blurred, and thresholded to isolate the logo
2. **Logo Detection**: Monitors pixel count in defined regions to detect logo presence
3. **Pattern Analysis**: Tracks logo absence duration to distinguish dots (short) from dashes (long)
4. **Morse Decoding**: Converts detected patterns into morse code and translates to text

## Demo

[![Watch the demo](http://img.youtube.com/vi/HtsE81AixrQ/0.jpg)](https://www.youtube.com/watch?v=HtsE81AixrQ)

## Requirements

- Python 3.9+
- Poetry

## License

This project is for educational purposes only.

## Acknowledgments

Inspired by the hidden morse code message in Stranger Things Season 4 trailer.

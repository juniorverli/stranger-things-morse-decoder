# Morse Code Decoder - Stranger Things Trailer

This project was created to detect and decode the morse code message hidden in one of the Stranger Things Season 4 trailers. The Python script uses **computer vision** techniques to analyze the **Netflix logo**, detecting when it disappears and reappears to decode the morse pattern.

<p align="left">
  <img src="assets/morseCode_StrangerThingsTrailer.gif" width="601" height="342">
</p>

## Features

- Real-time Netflix logo detection using OpenCV
- Morse code pattern recognition from blinking logo

## Technologies

- **OpenCV** - Computer vision and image processing
- **NumPy** - Numerical computing
- **CVZone** - Computer vision utilities
- **uv** - Dependency management

## Installation

This project uses [uv](https://docs.astral.sh/uv/) for dependency management. The dependencies are pinned to Python 3.9.12, which uv downloads automatically if it is not already installed.

1. Install uv (if not already installed):
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

2. Clone the repository:
```bash
git clone https://github.com/juniorverli/stranger-things-morse-decoder
cd stranger-things-morse-decoder
```

3. Install dependencies:
```bash
uv sync
```

## Usage

### 1. Run the Decoder

Execute the morse code decoder:
```bash
uv run python main.py
```

**Controls:**
- **Q**: Quit decoder

The decoded message will be displayed in real-time and printed to console when complete.

### 2. Headless mode

Pass `--headless` to run without opening an OpenCV window. The video is processed as fast as possible, and the Morse code and the decoded message are printed to stdout when it ends:
```bash
uv run python main.py --headless
```

Without the flag, the decoder behaves as before and shows the live window.

### 3. Run in Docker

A container cannot show an OpenCV window, so the image runs the decoder in headless mode on `assets/StrangerThings4.mp4`:
```bash
docker build -t morse-decoder .
docker run --rm morse-decoder
```

The image installs Python 3.9.12 and the locked dependencies with `uv sync --locked`, plus the system libraries that `opencv-python` needs (`libgl1`, `libglib2.0-0`). The README GIF and still image are excluded by `.dockerignore`.

## Tests

The tests use [pytest](https://docs.pytest.org/), installed with the `dev` dependency group:
```bash
uv sync --locked
uv run pytest
```

They cover the Morse encoder/decoder, the frame-to-Morse state machine (using synthetic pixel counts), and a full headless run on the sample video. The headless test takes about ten seconds. The same command runs in GitHub Actions on every push and pull request.

## How It Works

1. **Frame Processing**: Each video frame is converted to grayscale, blurred, and thresholded to isolate the logo
2. **Logo Detection**: Monitors pixel count in defined regions to detect logo presence
3. **Pattern Analysis**: Tracks logo absence duration to distinguish dots (short) from dashes (long)
4. **Morse Decoding**: Converts detected patterns into morse code and translates to text

## Demo

[![Watch the demo](http://img.youtube.com/vi/HtsE81AixrQ/0.jpg)](https://www.youtube.com/watch?v=HtsE81AixrQ)

## Requirements

- Python 3.9.12 (managed by uv)
- uv

## License

This project is for educational purposes only.

## Acknowledgments

Inspired by the hidden morse code message in Stranger Things Season 4 trailer.

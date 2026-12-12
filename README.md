# stranger-things-morse-decoder

Detects and decodes the Morse code hidden in the Netflix logo of a Stranger Things Season 4 trailer, using OpenCV.

<p align="left">
  <img src="assets/morseCode_StrangerThingsTrailer.gif" width="601" height="342">
</p>

## Why

The trailer hides a Morse code message in its Netflix logo: the logo blinks, and the length of each blink and pause carries the message. Counting those by eye, frame by frame, is slow and easy to get wrong. This project reads the logo's visibility from the video with OpenCV, turns the timing into Morse code, and translates it to text.

## What it does

1. Converts each video frame to grayscale, blurs it, and thresholds it to isolate the logo.
2. Counts the bright pixels inside the logo region defined in `NetflixLogoPos.json`. A count at or above the threshold means the logo is visible.
3. Turns the timing of visible and hidden stretches into dots, dashes, and character and word separators.
4. Translates the Morse string into text with the alphabet in `morse_code.py`.

```mermaid
flowchart LR
    video["assets/StrangerThings4.mp4"] --> pre["Preprocess: grayscale, blur, threshold"]
    pre --> count["Detect: pixel count in logo region"]
    count --> state["MorseCodeDecoder: timing to dots and dashes"]
    state --> text["morse_code.from_morse"]
    text --> out["Window or stdout"]
```

| File | Purpose |
| --- | --- |
| `main.py` | Frame loop, logo detection, Morse state machine, command-line entry point |
| `morse_code.py` | Morse alphabet and text translation |
| `NetflixLogoPos.json` | Position and size of the logo region in the video |
| `tests/` | pytest suite |
| `assets/` | Sample video, plus the GIF and still image used in this README |

## Quickstart

You need [uv](https://docs.astral.sh/uv/). The project pins Python 3.14 in `.python-version`; uv downloads it if it is not already installed.

```bash
git clone https://github.com/juniorverli/stranger-things-morse-decoder
cd stranger-things-morse-decoder
uv sync --locked
```

Run the decoder with a window (press Q to quit):

```bash
uv run python main.py
```

Run it headless. No window opens; the video is processed and the result is printed to stdout when it ends:

```bash
uv run python main.py --headless
```

Run it in Docker. A container has no display, so the image always runs headless:

```bash
docker build -t stranger-things-morse-decoder .
docker run --rm stranger-things-morse-decoder
```

Run the commands from the repository root. The video and `NetflixLogoPos.json` are opened by relative path.

## Tests

```bash
uv run pytest
uv run ruff check .
```

The pytest suite covers the Morse encoder and decoder, the frame-to-Morse state machine (fed with synthetic pixel counts), and a full headless run on the sample video. The headless test takes about ten seconds.

CI runs on every push and pull request: a lockfile check and ruff, the pytest suite, and a Docker build followed by a headless run that checks the decoded message.

## Design decisions and limits

- **Fixed logo region.** `NetflixLogoPos.json` holds one region, measured on the sample trailer. Another video needs a new region and probably new thresholds.
- **Timing is counted in frames, not seconds.** A dot is 2 frames without the logo, a dash is 5, and the pauses are fixed frame counts in `DetectionConfig`. The decoder therefore assumes the sample video's frame rate.
- **Window mode is not real-time playback.** The loop waits only 1 ms between frames (`cv2.waitKey(1)`), so it does not follow the video's frame rate.
- **The run ends on a long break.** The decoder stops after 120 consecutive frames without the logo.
- **Unknown Morse sequences are skipped.** Decoding is lenient: an unknown sequence prints a warning and is left out of the text.
- **Python 3.14.** The project moved from Python 3.9.12, which is end-of-life. Dependencies are pinned in `pyproject.toml` and locked in `uv.lock`.
- **Third-party material in `assets/`.** The video, GIF and image come from the trailer. They are not covered by this project's MIT license. They are kept for the demo and the headless test.

## Demo

[![Watch the demo](http://img.youtube.com/vi/HtsE81AixrQ/0.jpg)](https://www.youtube.com/watch?v=HtsE81AixrQ)

## Third-party assets

The files below are excerpts of a Stranger Things trailer. They are included only as sample input, to demonstrate and test the decoder:

- `assets/StrangerThings4.mp4`: the sample video the decoder reads.
- `assets/morseCode_StrangerThingsTrailer.gif`: the animated GIF shown at the top of this README.
- `assets/StrangerThings_Moment.jpg`: a still image from the trailer.

Stranger Things and the footage belong to Netflix. These files are not covered by this repository's MIT license. This project is not affiliated with or endorsed by Netflix.

## License

MIT. See [LICENSE](LICENSE). The MIT license covers the code and documentation only, not the third-party files listed in [Third-party assets](#third-party-assets).

# Town Captions

Turn a timed word list into animated ASS subtitles for vertical videos. Each word pops in at a configurable height so the editor can keep faces visible. Built for a six-second animation prototype with AI assistance.

## Quick start

Use Python 3.9+ and FFmpeg with libass.

    python captions.py example.json words.ass
    ffmpeg -i input.mp4 -vf "ass=words.ass" -c:a copy output.mp4
    python -m unittest

Each JSON row holds start and end times in seconds, plain text, and vertical position on a 720 × 1280 canvas. Times round to centiseconds. Use ordered, non-overlapping intervals. The example uses Montserrat Thin ExtraBold if installed. Font substitution can change text width.

Supply your own timings and video. The tool does not generate speech or automatic transcripts. No third-party media is bundled.

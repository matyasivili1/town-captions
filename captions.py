import argparse
import json
from pathlib import Path

HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Main,Montserrat Thin ExtraBold,66,&H0036F8FF,&H00FFFFFF,&H00030305,&H80000000,0,0,0,0,100,100,0,0,1,6,3,5,0,0,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

def stamp(cs):
    minutes, rest = divmod(cs, 6000)
    return f"{minutes//60}:{minutes%60:02}:{rest//100:02}.{rest%100:02}"


def render(rows):
    lines = [HEADER]
    previous = 0
    for start, end, word, y in rows:
        a, b = round(start * 100), round(end * 100)
        if a < previous or b <= a or not 0 < y < 1280:
            raise ValueError(f"Bad timing or position for {word!r}")
        if not word.strip() or any(c in word for c in "{}\\\r\n"):
            raise ValueError("Use plain text")
        effect = (rf"{{\pos(360,{int(y)})\fscx74\fscy74"
                  r"\t(0,68,\fscx108\fscy108)\t(68,135,\fscx100\fscy100)}")
        lines.append(f"Dialogue: 0,{stamp(a)},{stamp(b)},Main,,0,0,0,,{effect}{word}\n")
        previous = b
    return "".join(lines)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description="Generate portrait ASS captions from JSON.")
    cli.add_argument("source", type=Path)
    cli.add_argument("output", type=Path)
    args = cli.parse_args()
    args.output.write_text(render(json.loads(args.source.read_text(encoding="utf8"))), encoding="utf8")

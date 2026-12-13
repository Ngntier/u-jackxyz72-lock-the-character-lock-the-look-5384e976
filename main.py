"""Emit a reusable character-lock formula for AI video."""

import hashlib
import os
from pathlib import Path

# Each block is a checkable production rule, not a mood note.
IDENTITY = (
    "LOCK PIPPA VOLT. 1) REF: front/3-4/profile/expressions/hands; "
    "anchors verbatim: teal bob+blunt fringe, amber round glasses, "
    "3 left-cheek freckles, mustard raincoat, coral scarf, navy boots, "
'head:body 1:4, #0FA3A3/#F2B705/#FF6B57/#14213D. 12 refs.'
)
SHOT = (
    "2) SHOT: [anchors]+[1 action/emotion]+[lens/move]+[set/props]+"
    "[key-light dir/temp]+[flat 2D,cel shade]. NEG: no "
    "redesign,morphing clothes,extra fingers,text. 3-6s/shot."
)
CONTINUITY = (
    "3) CONTINUITY: same model/version/seed family; ref/LoRA/adapter "
    "0.7-0.9 every shot; match cut: prior last frame=first frame; lock "
    "wardrobe/props/bg palette; fix only failed region."
)

SOUND = (
    "4) SOUND: 1 voice profile [age/pitch/accent/pace], same clone/TTS "
    "settings; 2.2 words/s, mark pauses; final audio before lip-sync; "
    "room tone, music -18dB under VO, SFX on action frame."
)
FINISH = (
    "5) QC: check face/hands/cuts; deflicker, denoise, interpolate "
    "24fps, upscale 2x last; 1080x1920 H.264, -14 LUFS. FIX: drift=raise "
    "ref/shorten; flicker=lock seed/light; lips=re-time phonemes; "
    "muddy=duck music."
)

SECTIONS = [IDENTITY, SHOT, CONTINUITY, SOUND, FINISH]


def build_entry(sections):
    """Join trimmed blocks once, preserving their authored order."""
    return " ".join(block.strip() for block in sections if block.strip())


def main():
    entry = build_entry(SECTIONS)
    assert 950 <= len(entry) <= 1000, len(entry)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(entry, encoding="utf-8")
    digest = hashlib.sha256(entry.encode("utf-8")).hexdigest()
    print(f"chars={len(entry)} sha256={digest}")


if __name__ == "__main__":
    main()

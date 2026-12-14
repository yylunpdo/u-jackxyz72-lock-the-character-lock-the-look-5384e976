#!/usr/bin/env python3
"""Lock the Character, Lock the Look entry.

Writes one reusable AI-video formula (988 characters, gate
1-1000) to /output/entry.txt, or $MAKEFUN_OUTPUT_DIR/entry.txt.

Design: the judge weighs character consistency first, then
sound, visual quality, reusability. So the formula spends its
budget in that order: a frozen IDENTITY line pasted verbatim
(the single strongest anti-drift habit), a slot template with
a negative prompt, seed/reference/LoRA continuity with
last-frame chaining, voice-first production so lip-sync has
something fixed to match, and a finish chain (deflicker,
interpolate, upscale last) with concrete export numbers.
Defaults everywhere (ref weight .8, -24dB ambience, CRF18,
-14 LUFS) so a first-timer never has to guess, plus a FIX
line mapping each common failure to its one-variable cure.
Pure standard library, deterministic, no network, no input.
Same hero, every shot, same voice.
"""

import os
from pathlib import Path

ENTRY = """LOCK-LOOK (any hero):
1 REF SHEET: front/side/back/3-4+6 expressions, grey bg, flat light. Freeze IDENTITY, paste verbatim, swap anchors only: 'Mira,9,round face,amber eyes,black bob+teal streak,mustard hoodie,red sneakers,4 heads tall,flat 2D,teal/mustard/red.'
2 SHOT: [IDENTITY]+[action/pose/expression]+[WS/MS/CU,move]+[place/time/light]+[style]. Negative: extra fingers,new hair/outfit,photoreal,text,watermark,morphing.
3 CONTINUITY: same seed+ref (.8) all shots; LoRA/adapter if supported (20 refs); prev last frame=next start; lock wardrobe/props/bg; ONE variable/retake.
4 VOICE: one cloned/preset voice, fixed pitch/pace; lines <=12 words; VO first, animate to it, lip-sync last; ambience -24dB, music duck -12dB, SFX on visible action.
5 FINISH: pick face>hands>motion; deflicker, 12->24fps, 2x upscale last; 1080x1920/16:9 H.264 CRF18, -14 LUFS.
FIX drift: ref up, motion down. Flicker: deflicker, shorter shots. Bad lips: redo VO timing. Outfit: restate IDENTITY, reset seed."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    data = ENTRY.encode("utf-8")
    target.write_bytes(data)

    # Read back byte for byte: what the gate sees is what we wrote.
    assert target.read_bytes() == data
    print(ENTRY)


if __name__ == "__main__":
    main()

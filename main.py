"""Lock the Character, Lock the Look — reusable AI-video formula.

Writes the formula (<=1000 characters) to entry.txt in
$MAKEFUN_OUTPUT_DIR (default /output).
"""
import os

ENTRY = """LOCK THE LOOK: reusable animation formula
1 SHEET: front/side/back 6 expressions, 4 poses. ANCHORS verbatim: [name/age,face,eyes,hair+colour,skin,outfit+colours,prop,proportions] "Milo,9,round face,amber eyes,teal bob+red clip,mustard hoodie,navy shorts,blue mug,head:body 1:3."
2 LOCK: same seed+reference/ID (or LoRA/adapter) each shot; wardrobe/props/bg fixed, change on-screen. Transition: end pose/object=next opening.
3 TEMPLATE: "[ANCHORS],[action+emotion],[place/time],[camera+move],[lighting],[style]. Negative: extra fingers,changed face/hair/outfit,morphing,text." Storyboard first; 1 action/3-5s.
4 SOUND: one voice ID/clone/character, fixed pitch/pace; dialogue first, shots timed to it, lip-sync last; cue ambience/music/SFX to action (creak=door,sting=reveal); voice -14/music -24 LUFS.
5 FINISH: upscale 2x, interpolate 24/30fps, deflicker; export 1080x1920 H.264 12-16Mbps.
FIX: drift>raise ref weight,shorten; outfit swap>anchors first; flicker>less motion; artifacts>regen shot.
"""

def main():
    assert 1 <= len(ENTRY) <= 1000, f"entry must be 1-1000 chars, got {len(ENTRY)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()

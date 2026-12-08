# Scene-Locked: The Milo Animation Formula — Teal-Scarf Bible

import os

LINE = "TEAL-SCARF CONTINUITY BIBLE, first in every prompt: Milo, orange tabby, cream muzzle/chest, torn left ear tip, green eyes, teal scarf knotted left, brass rain lantern, amber glass; 2D storybook, ink outlines, blue-grey rain, lantern the only warm light. SHOT RECIPE: bible + action + camera move + 'rain streaks, wet cobblestone shine, no text, no extra characters.' CHAIN, NEVER RESTART: Midjourney --cref [Milo sheet] --cw 100 --ar 16:9, 5 keyframes; Runway Gen-4 image-to-video 5s/shot, seed locked, low camera motion, each last frame seeds the next; 24fps. SOUND SIGNATURE: rain -24dB ducking under action, lantern glass ticks + 174Hz hum, harbour bell twice, wet-paw squeaks, music box A minor 72bpm, chirps only. SCENES: 1 street wide, Milo enters left; 2 close-up, lantern dies; 3 shakes off rain, relights it; 4 glow blooms, rain turns gold; 5 pull-back, warm window answers. CONTINUITY PASS: freeze shots where scarf knot, ear tear or eye colour drifts; regenerate, never patch."


def main():
    assert 1 <= len(LINE) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt","w",encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt",encoding="utf-8") as f:
        assert f.read() == LINE


if __name__ == "__main__":
    main()

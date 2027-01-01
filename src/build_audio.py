#!/usr/bin/env python3
"""
Generate timing.json and captions.srt for the 60s Branch Education-style
Smartphone Microchip 3D explainer (with optional edge-tts neural Hindi voice).
"""
import argparse
import asyncio
import json
import os
import sys

SCRIPT_BEATS = [
    (0.0, 9.0, [
        (0.3, 3.1, "Kabhi socha hai? Phone screen par ek tap karte ho,"),
        (3.1, 6.0, "aur turant video chal jaati hai ya app khul jaata hai!"),
        (6.0, 8.8, "Andar aisa kya hai jo itni tezi se kaam karta hai?"),
    ]),
    (9.0, 19.0, [
        (9.3, 13.0, "Iske peeche hai phone ka sabse chhota, powerful dimaag —"),
        (13.0, 16.0, "Microchip, jise hum Processor kehte hain."),
        (16.0, 18.8, "Nakhun ke size ka ek chhota sa silicon tukda."),
    ]),
    (19.0, 29.0, [
        (19.3, 22.8, "Ye chip layered silicon die aur metal lid se bani hai."),
        (22.8, 26.2, "Neeche substrate aur hundreds of tiny solder balls."),
        (26.2, 28.8, "Chaliye is silicon die ke andar zoom karein."),
    ]),
    (29.0, 39.0, [
        (29.3, 32.8, "Jaise hi screen touch hoti hai, tiny electric signals"),
        (32.8, 36.2, "bent copper lines se hote huye aage bhaagte hain,"),
        (36.2, 38.8, "aur vertical vias se crossing layers paar karte hain."),
    ]),
    (39.0, 52.0, [
        (39.3, 42.6, "Andar hain billions of microscopic switches — Transistors."),
        (42.6, 45.8, "Har transistor sirf ON (1) ya OFF (0) karta hai."),
        (45.8, 48.6, "Yellow gate khulte hi cyan channel ban jaata hai,"),
        (48.6, 51.8, "aur croreon switches ek second mein calculations solve karte hain."),
    ]),
    (52.0, 60.0, [
        (52.3, 55.6, "Toh screen par dikhne wala ye fast magic"),
        (55.6, 59.6, "ek chhoti si silicon chip ke electric switches ka kamaal hai!"),
    ]),
]

FULL_TEXT = (
    "Kabhi socha hai? Tum bas phone ki screen par ek tap karte ho, aur turant video chal jaati hai "
    "ya app khul jaata hai! Lekin phone ke andar aisa kya hai jo itni tezi se kaam karta hai? "
    "Iske peeche hai phone ka sabse chhota, lekin sabse powerful dimaag — Microchip, jise Processor kehte hain. "
    "Ye chip tumhare nakhun ke size ke ek Silicon ke tukde se bani hoti hai. Agar hum iske andar zoom karein, "
    "toh isme billions of microscopic switches hote hain, jinhe Transistors kehte hain. Har transistor sirf do "
    "kaam karta hai — ON ya OFF, yaani 1 aur 0. Jaise hi tum screen touch karte ho, tiny electric signals "
    "copper lines se hote huye in transistors tak pahunchte hain. Ek second mein ye billions of switches "
    "croreon baar ON-OFF hokar calculations solve karte hain, aur turant tumhari screen par photo, app ya video "
    "dikha dete hain. Yani screen par dikhne wala ye magic asal mein ek chhoti si silicon chip ke andar bijli "
    "ke switches ka kamaal hai!"
)

def fmt_srt(sec: float) -> str:
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def write_timing_and_srt(out_dir: str, engine: str = "timing-only"):
    os.makedirs(out_dir, exist_ok=True)
    cues = []
    beats = []
    for bi, (bs, be, lines) in enumerate(SCRIPT_BEATS):
        beats.append({"index": bi, "start": bs, "end": be})
        for s, e, txt in lines:
            cues.append({"start": s, "end": e, "text": txt})

    timing_path = os.path.join(out_dir, "timing.json")
    with open(timing_path, "w", encoding="utf-8") as f:
        json.dump({
            "duration": 60.0,
            "engine": engine,
            "voice": "hi-IN-MadhurNeural" if engine == "edge-tts" else None,
            "beats": beats,
            "cues": cues,
            "full_text": FULL_TEXT,
        }, f, ensure_ascii=False, indent=2)

    srt_path = os.path.join(out_dir, "captions.srt")
    with open(srt_path, "w", encoding="utf-8") as f:
        for i, c in enumerate(cues, 1):
            f.write(f"{i}\n{fmt_srt(c['start'])} --> {fmt_srt(c['end'])}\n{c['text']}\n\n")

    print(f"Wrote {timing_path} and {srt_path} ({len(cues)} cues, engine={engine})")

async def try_edge_tts(out_wav: str, voice: str = "hi-IN-MadhurNeural"):
    import edge_tts
    tmp_mp3 = out_wav.replace(".wav", ".mp3")
    comm = edge_tts.Communicate(FULL_TEXT, voice, rate="+6%")
    await comm.save(tmp_mp3)
    import subprocess
    subprocess.check_call([
        "ffmpeg", "-y", "-i", tmp_mp3, "-ar", "48000", "-ac", "1", out_wav
    ], stderr=subprocess.DEVNULL)
    os.remove(tmp_mp3)
    return True

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", default="projects/smartphone-microchip-3d/audio")
    ap.add_argument("--timing-only", action="store_true")
    args = ap.parse_args()

    engine = "timing-only"
    if not args.timing_only:
        out_wav = os.path.join(args.out_dir, "voice.wav")
        os.makedirs(args.out_dir, exist_ok=True)
        try:
            asyncio.run(try_edge_tts(out_wav))
            engine = "edge-tts"
            print(f"Synthesized Hindi voiceover -> {out_wav}")
        except Exception as e:
            print(f"edge-tts unavailable ({e}); falling back to timing-only.", file=sys.stderr)
            engine = "timing-only"
    write_timing_and_srt(args.out_dir, engine=engine)

if __name__ == "__main__":
    main()

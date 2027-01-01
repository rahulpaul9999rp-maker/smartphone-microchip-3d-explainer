# Smartphone Microchip 3D Explainer (`branch-hardware-3d` · 9:16)

Branch Education–style **60-second `9:16` (`1080×1920`, `30 fps`)** 3D hardware cutaway film explaining how a smartphone microchip/processor works — built with Three.js inside [`doorlessai/explainer-video`](https://github.com/doorlessai/explainer-video) and upgraded with **10 cinematic rendering layers**.

## Direct Video Download
- **[`smartphone-microchip-3d-cinematic-9x16.mp4`](https://raw.githubusercontent.com/rahulpaul9999rp-maker/smartphone-microchip-3d-explainer/main/smartphone-microchip-3d-cinematic-9x16.mp4)** (`39 MB`, `1080×1920`, `30 fps`, `60.0s`, H.264 `crf 21` + exact `-14.0 LUFS` AAC stereo, `+faststart`)
- **[`captions/smartphone-microchip-3d-cinematic-9x16.srt`](captions/smartphone-microchip-3d-cinematic-9x16.srt)** (18 synced Hinglish subtitle cues)

![QA Contact Sheet](previews/smartphone-microchip-3d-cinematic-qa.jpg)

## Verified Specs
| Metric | Value |
| --- | --- |
| Resolution / FPS | `1080×1920` (9:16) · `30 fps` · `1,800` frames |
| Duration | `60.000s` |
| Video Codec | H.264 (`yuv420p`, `+faststart`, GitHub-ready `39 MB` from `102 MB` `crf 17` master) |
| Audio Codec | AAC stereo, `48 kHz`, `192 kbps` (`editorial_pulse` BGM + 27 Foley SFX) |
| Loudness | **`-14.0 LUFS`** integrated · **`-0.9 dBTP`** true peak · `2.3 LU` LRA |
| Readcheck QA | `passed: true` (`minPixelStd: 40.04`, `maxMotionDiff: 90.15`, zero issues) |

## 10 Cinematic Rendering Layers
1. **Bump / Relief Maps:** Micro-aggregate concrete desk (`0.036`), raised PCB copper traces & via craters (`0.022`), etched silicon lithography relief (`0.032`).
2. **Clearcoat (`MeshPhysicalMaterial`):** Phone display glass (`1.0`), polished silicon die (`0.96`), ceramic SMDs (`0.78`), back glass (`0.94`), sapphire camera lenses (`1.0`).
3. **Ambient Occlusion:** Contact AO pads under every IC package, solder ball landing pad, substrate stack, SMD bank & phone body + `2048×2048` soft PCF shadows.
4. **Studio HDRI Lighting:** High-contrast `1024×512` equirectangular softboxes with negative-fill dark bands via `PMREMGenerator.fromEquirectangular()`.
5. **Roughness Maps:** Anisotropic brushed metal & copper trace roughness maps + troweled concrete desk roughness variation.
6. **Mirror-like Reflections:** Dynamic diagonal softbox sheen across OLED glass + thin-film iridescent (`iridescence: 0.46`) silicon wafer die sheen.
7. **Particle Systems (`THREE.Points`):** 260 glowing cyan carriers along bent copper runs & spiraling down plated vertical vias + 180-particle transistor channel burst when `ON · 1`.
8. **Volumetric Glow / Haze:** Layered additive bloom around the active yellow transistor gate (`#FBEC65`), cyan conducting channel (`#30D7F4`), hero copper path & vias.
9. **Optical Macro Bokeh (DoF):** Soft half-res feathered blur on Beat 4 (copper traces) and Beat 5 (transistor cutaway) keeping the focal plane razor-sharp.
10. **Cinematic Color Grading:** `ACESFilmicToneMapping` (`exposure: 1.06`) with cool-slate/cyan shadow depth vs warm golden-copper highlights.

## Full-Resolution Close-Ups
| Copper Traces & Vertical Vias (`34s`) | Planar Transistor `ON · 1` (`45s`) |
| :---: | :---: |
| ![Copper Traces](previews/key_34s_traces.png) | ![Transistor](previews/key_45s_transistor.png) |

## 60-Second Shot Plan
| Beat | Time | Shot |
| --- | --- | --- |
| 1 | `0–9s` | Daylight concrete worktop, OLED tap ripple, back shell lifts off revealing dense L-shaped motherboard |
| 2 | `9–19s` | Oblique motherboard crane shot, yellow `#FBEC65` Power VRMs light in sequence around `Processor Chip` |
| 3 | `19–29s` | Exploded silicon stack: lid, iridescent `Silicon Die`, green `Substrate`, `21×19` solder balls & gold lands |
| 4 | `29–39s` | Macro fly-through along bent copper traces with cyan carriers & spiraling `Vertical Vias` |
| 5 | `39–52s` | Planar cutaway `Transistor` toggling `ON · 1` / `OFF · 0` + pullback revealing 5×5 shimmering array |
| 6 | `52–60s` | Close daylight concrete reassembly lowering board & glowing OLED display into titanium shell |

## Notes
- Voiceover (`edge-tts`) could not be synthesized in the offline build sandbox because `speech.platform.bing.com` was unreachable; audio contains the `-14.0 LUFS` `editorial_pulse` BGM + 27 synced Foley SFX, with Hinglish subtitles synced on-screen and in `.srt`.

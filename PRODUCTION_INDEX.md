# BSNL DOCUMENTARY — VISUAL PRODUCTION INDEX & SFX CUE SHEET

**Project:** BSNL – The Fall of a Telecom Giant  
**Brand:** Trending Gyan11  
**Technical Specs:** 1920×1080 (16:9) · 30 FPS · H.264 (`yuv420p`, CRF 17, `+faststart`) · Audio: AAC 48 kHz Stereo (`192 kbps` procedural SFX, zero music)  
**Visual Design System:** Deep Navy (`#192E49 → #101E30 → #07111F`) · Slate Navy `#16263A` · BSNL Orange `#F58220` · Golden Yellow `#FDBB30` · Crimson Red `#FF4545` · Emerald Green `#20D68A`  
**Typography:** Mukta ExtraBold (Hindi Headings) · Noto Sans Devanagari Medium (Supporting Hindi Text) · Inter ExtraBold/Bold/SemiBold/Medium (Numbers & English Labels)

---

## Exported Standalone Assets (Phase 1 Test Pack — With Synced SFX)

| Asset # | Asset Name | Video MP4 (with SFX) | Standalone SFX Stem | Duration | Resolution / FPS | Source Code | Verified Data Source |
|---|---|---|---|---:|---|---|---|
| 01 | BSNL Nationwide Infrastructure (3D) | `outputs/01_BSNL_Infrastructure_3D.mp4` | `assets/sfx/01_BSNL_Infrastructure_3D_sfx.wav` | 10.0s | 1920×1080 · 30 FPS | `src/scenes/scene01_infrastructure_3d.html` | PIB (`PRID=2238369`, Mar 11, 2026; `PRID=2226566`, Feb 11, 2026); Rajya Sabha reply (Jul 24, 2024) |
| 02 | BSNL Net Loss Surge (₹14,904 Cr vs ₹15,500 Cr) | `outputs/02_BSNL_Loss_Surge_Chart.mp4` | `assets/sfx/02_BSNL_Loss_Surge_Chart_sfx.wav` | 10.0s | 1920×1080 · 30 FPS | `src/scenes/scene02_loss_comparison_chart.html` | Lok Sabha / Rajya Sabha written replies (MoS Communications); PIB (`PRID=2131702`, May 27, 2025) |

---

## Optional Editor Sound Design (SFX) Cue Notes

### Asset 01 — `01_BSNL_Infrastructure_3D.mp4` (10.0s)
| Timecode | Visual Event | Recommended SFX |
|---|---|---|
| `00:00.0` | Low-angle macro dolly along 3D metallic lattice tower | **Telecom Tower:** Low electronic hum + subtle atmospheric bed |
| `00:01.4 – 00:04.8` | Left metric cards & mechanical counters (`67,340`, `6.8+`, `15,500`) | **Financial/Stat Counter:** Soft mechanical counting ticks |
| `00:02.2 – 00:03.6` | Optical fiber conduits ignite & data packets begin flowing | **Network Connection / Data Transfer:** Digital connection pulse + soft digital transmission |
| `00:03.8` | Smooth orbital pullback to isometric network overview | **3D Transition:** Subtle cinematic whoosh |
| `00:05.2 – 00:08.2` | Swadeshi 4G Rollout Card (`97,906` Installed vs `96,103` ON-Air) | **Final Reveal:** Clean electronic sweep + soft bass swell |

### Asset 02 — `02_BSNL_Loss_Surge_Chart.mp4` (10.0s)
| Timecode | Visual Event | Recommended SFX |
|---|---|---|
| `00:00.2 – 00:01.4` | Title reveal & chart gridline draw | **Timeline / Grid:** Subtle precision ticking |
| `00:01.8 – 00:03.6` | FY 2018–19 Bar Growth (`₹0 → ₹14,904 करोड़`) | **Financial Counter:** Mechanical rising counter |
| `00:02.9 – 00:04.8` | FY 2019–20 Peak Loss Bar (`₹0 → ₹15,500 करोड़`) + Peak Badge | **Financial Loss:** Deep cinematic impact at `00:04.5` |
| `00:04.9 – 00:05.7` | Threshold comparison line & `+₹596 Cr (+4.0%)` callout | **Data Highlight:** Crisp digital lock-in pulse |
| `00:07.3 – 00:09.0` | Multi-year trajectory sparkline (`FY18–FY25`) draws across | **Final Reveal:** Subtle electronic sweep + deep cinematic bass |

---

## Rendering Command (Repeatable)
```bash
python3 scripts/render_scene.py src/scenes/scene01_infrastructure_3d.html outputs/01_BSNL_Infrastructure_3D.mp4
python3 scripts/render_scene.py src/scenes/scene02_loss_comparison_chart.html outputs/02_BSNL_Loss_Surge_Chart.mp4
```

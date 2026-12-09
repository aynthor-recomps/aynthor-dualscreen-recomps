[← Guide](README.md)

# 1. Thor hardware

| | Top screen | Bottom screen |
|---|---|---|
| Resolution | 1920 × 1080 (16:9) | **1240 × 1080** (almost square, 1.15:1) |
| Image size | 132.8 × 74.7 mm | 75.1 × 65.4 mm |
| Android display number | Display 0, the main one | Display 4, "Screen-2" (seen in two projects) |
| Type | Default | `FLAG_PRESENTATION`, with its own touch |
| Refresh rate | 120 Hz | 120 Hz measured by FF7; 60 Hz according to Showdown DS |

> **Never hardcode the number 4.** Ask Android for the list of presentation displays; the number may change with another device or firmware.

| Component | Thor used in the projects' tests |
|---|---|
| Chip | Snapdragon 8 Gen 2 (QCS8550) |
| GPU | Adreno 740, Vulkan |
| System | Android 13 (API 33) |
| Architecture | `arm64-v8a` |

The **Thor Lite** has a Snapdragon 865 (Adreno 650) and 8 GB, about half as fast: every port must run on it. See [the four models](10-thor-field-notes.md#the-four-models). Always write down which one was tested.

## What this means for a port

| Fact | Consequence |
|---|---|
| The bottom screen is almost square | A stretched 16:9 or 4:3 image looks wrong. Design for 1240 × 1080 or use bars |
| It is small | Text of at least 32 px. Touch targets of 110 px (about 6.7 mm) |
| Thumbs stay on the controls | Touch is for quick actions, not continuous action |
| The navigation bar takes about 70 px | Turn on full screen for the **bottom** window too |
| The Thor has a Nintendo-style layout | A and B are swapped compared to Xbox. Offer a swap option |
| The battery drains while playing on 900 mA USB | Measure performance with a charged battery; FF7 dropped from 39 to 21 FPS at 5% |

## Performance budget

Lightning Returns measured the cost of the second screen on the Thor at 60 fps: **1% low of 44.4 versus 44.5 fps, and +0.4 W**. The secret is to draw on **its own thread, at 30–40 fps**, never on the game's threads. That is our target.

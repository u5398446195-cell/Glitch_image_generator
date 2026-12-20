<!-- BANNER: put a wide glitched image in assets/banner.png (about 1200 x 400) -->
<p align="center">
  <img src="assets/banner.png" alt="Glitch Image Generator banner" width="100%">
</p>

<h1 align="center">Glitch Image Generator</h1>

<p align="center">
  Turn any picture into glitch art with a single Python script.<br>
  Cuts, pixel shifts, RGB splits, scanlines and filters — random every time, reproducible with a seed.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-black?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Pillow-required-black?style=flat-square" alt="Pillow">
  <img src="https://img.shields.io/badge/modes-5-black?style=flat-square" alt="5 modes">
  <img src="https://img.shields.io/badge/filters-16-black?style=flat-square" alt="16 filters">
</p>

---

## Before / After

<!-- Put one source image and its glitched version in assets/ -->
| Before | After |
| :---: | :---: |
| <img src="assets/before.png" alt="Source image" width="400"> | <img src="assets/after.png" alt="Glitched image" width="400"> |

## Gallery

<!-- Put 6 glitched images in assets/ (example_1.png ... example_6.png) -->
| | | |
| :---: | :---: | :---: |
| <img src="assets/example_1.png" alt="Example 1" width="260"> | <img src="assets/example_2.png" alt="Example 2" width="260"> | <img src="assets/example_3.png" alt="Example 3" width="260"> |
| <img src="assets/example_4.png" alt="Example 4" width="260"> | <img src="assets/example_5.png" alt="Example 5" width="260"> | <img src="assets/example_6.png" alt="Example 6" width="260"> |

---

## Features

- **5 modes**, from a light touch to total chaos
- **16 filters**, including 4 that mix two of your pictures together
- **Choose your filters** mode to build your own style
- **Seeds**: same seed + same mode = same image, so you can recreate a result you like
- **Batch generation**: make as many images as you want in one run
- **Safe engine**: the original image always stays visible and brightness is kept under control, so results stay readable

## Installation

**1. Clone the repo**

```bash
git clone https://github.com/u5398446195-cell/Glitch_image_generator.git
cd Glitch_image_generator
```

**2. Install Pillow** (Python 3.10 or newer)

```bash
pip install Pillow
```

> On macOS / Linux you may need `pip3` and `python3` instead of `pip` and `python`.

## Usage

**1. Add your images** to the `Source_images` folder, then list them at the top of `first.py`:

```python
IMAGE_PATHS = [
    "Source_images/my_image.jpg",
    "Source_images/another_image.png",
]
```

The first image is the base: every result has its size. The others are mixed in.

**2. Run the script**

```bash
python first.py
```

**3. Answer the questions**

```text
========== GLITCH ART ==========
1 - Soft
2 - Mid
3 - Hard
4 - Let it happen !
5 - Choose your filters

Choose your mode: 2
How many images do you want to generate? 3
Enter a seed (or press Enter for random seeds):
```

**4. Get your images** in `Your_glitched_images/`, named `glitch_<mode>_<seed>.png`.

## Modes

| # | Mode | Cuts | Image covered | Feel |
| :-: | --- | :-: | :-: | --- |
| 1 | Soft | 4 – 10 | ~40 % | A few clean glitches, the picture stays clear |
| 2 | Mid | 10 – 22 | ~60 % | Balanced, the best place to start |
| 3 | Hard | 18 – 35 | ~75 % | Heavy shifts, rotations and color splits |
| 4 | Let it happen ! | 8 – 40 | ~85 % | Pure randomness, every run is different |
| 5 | Choose your filters | 10 – 22 | ~60 % | Mid strength, with the filters **you** pick |

## Filters (mode 5)

Pick one or more numbers separated by spaces, e.g. `1 6 10`.

| # | Filter | Effect | # | Filter | Effect |
| :-: | --- | --- | :-: | --- | --- |
| 1 | BLUR | Soft blur | 9 | CONTOUR | Pencil outlines |
| 2 | SHARPEN | Sharper details | 10 | FIND_EDGES | Only the edges, neon on black |
| 3 | DETAIL | More texture | 11 | INVERT | Negative |
| 4 | CONTRAST | Stronger contrast | 12 | GRAYSCALE | Black and white |
| 5 | AUTOCONTRAST | Auto levels | 13 | DIFFERENCE ² | Difference of two pictures |
| 6 | POSTERIZE | Fewer colors, poster look | 14 | MULTIPLY ² | Darkens by mixing two pictures |
| 7 | SOLARIZE | Partly inverted colors | 15 | SCREEN ² | Lightens by mixing two pictures |
| 8 | EMBOSS | Relief, grey metal look | 16 | BLEND ² | See-through mix of two pictures |

² **Needs at least 2 images** in `IMAGE_PATHS`, otherwise the script asks you to pick other filters.

Strong filters (INVERT, FIND_EDGES, CONTOUR, SOLARIZE, EMBOSS, DIFFERENCE) are limited to one per cut and never applied at full strength.

## Seeds

- Press **Enter** → a random seed for every image.
- Type a number (**0 – 999999**) → the images use that seed, then seed + 1, seed + 2…

The seed is printed in the terminal and written in the file name, so you can always get an image back.

## Go further

A few settings at the top of `first.py`:

| Setting | Default | What it does |
| --- | :-: | --- |
| `ORIGINAL_OPACITY` | `0.15` | How much of the original image shows through |
| `MIN_BRIGHTNESS` | `35` | Results darker than this get brightened |
| `MAX_BRIGHTNESS` | `220` | Results brighter than this get darkened |

You can also edit the `MODES` dictionary to create your own mode: number of cuts, cut size, offsets, pixel shift, glitch chance, rotations and coverage.

## Project structure

```text
Glitch_image_generator/
├── first.py               # the generator
├── help.py                # Pillow cheat sheet (transforms, colors, filters)
├── Source_images/         # your input images
├── Your_glitched_images/  # generated images
└── assets/                # images used in this README
```

## Expo

See the results in the online exhibition: **[Glitch Expo](https://your-expo-link.vercel.app)** <!-- replace with your link -->

## Image credits

None of the source images used to create the glitched images belong to me. All rights go to their respective owners.
The example images in `Source_images/` come from the end of *Attack on Titan* (**spoiler warning**).
If you own one of these images and want it removed, open an issue and it will be taken down.

---

<p align="center">Made by <a href="https://github.com/u5398446195-cell">Tewfik</a></p>

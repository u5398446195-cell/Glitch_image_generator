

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

## Before / After with soft mode

<!-- Put one source image and its glitched version in assets/ -->
| Before | After |
| :---: | :---: |
| <img width="600" height="452" alt="b1622d27dae209b62a8dd84fc6e01721" src="https://github.com/user-attachments/assets/80a21f6c-dd43-4aa2-b7d3-2de242bdbe29" /> |<img width="600" height="452" alt="glitched_image_git" src="https://github.com/user-attachments/assets/53181837-6f1c-4de4-8248-b94c238fead3" />




## Gallery (i used two images to have a better result ) 

<!-- Put 6 glitched images in assets/ (example_1.png ... example_6.png) -->
| | | |
| :---: |
| <img width="1199" height="799" alt="Image_glitched_4" src="https://github.com/user-attachments/assets/fa964b52-e0ad-4e60-8a07-cec249a672fd" />
 | <img width="500" height="281" alt="Image_glitched_5" src="https://github.com/user-attachments/assets/278d7749-7399-4fb6-8885-bbcfc3c8db99" />
 | <img width="735" height="414" alt="Image_glitched_6" src="https://github.com/user-attachments/assets/09c0fe14-636b-4bd0-8d76-815e882c5f0e" />
 |
| <img width="882" height="576" alt="Image_glitched_2" src="https://github.com/user-attachments/assets/9d33e811-13e9-4986-b03a-76b0201ba197" />
 | <img width="736" height="414" alt="Image_glitched_3" src="https://github.com/user-attachments/assets/994ab5bd-3598-4d1b-92bf-857912ce09f3" />|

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

See the results in the online exhibition: **[Glitch Expo](https://gallery-glitch.vercel.app)**

## Image credits

None of the source images used to create the glitched images belong to me. All rights go to their respective owners.
The example images in `Source_images/` come from the end of *Attack on Titan* (**spoiler warning**).
If you own one of these images and want it removed, open an issue and it will be taken down.

---

<p align="center">Made by <a href="https://github.com/u5398446195-cell">Tewfik</a></p>

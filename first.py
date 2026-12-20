
from PIL import (
    Image, ImageFilter, ImageOps, ImageChops,
    ImageEnhance, ImageStat, ImageDraw
)
import random


# ==========================================
# 1. SETTINGS
# ==========================================

IMAGE_PATHS = [
    #Put your images here, the link should look like "Source_images/YOUR_IMAGE"

#You can remove those images to add yours 
# SPOIL WARNING: the images below are images from the end of snk
   "Source_images/ex3.jpg",
    "Source_images/ex2.jpg",
    "Source_images/ex1.jpg",

]

ORIGINAL_OPACITY = 0.15

MIN_BRIGHTNESS = 35
MAX_BRIGHTNESS = 220


# ==========================================
# 2. LOAD IMAGES
# ==========================================

images = []

for path in IMAGE_PATHS:
    try:
        img = Image.open(path).convert("RGB")
        images.append(img)
    except FileNotFoundError:
        print(f"Image not found: {path}")

if not images:
    raise ValueError("No images could be loaded.")

original_image = images[0]
W, H = original_image.size

images = [
    img.resize((W, H))
    for img in images
]


# ==========================================
# 3. MODES
# ==========================================

MODES = {

    "soft": {
        "cuts": (4, 10),
        "size": (0.18, 0.45),
        "offset": 20,
        "stripes": (1, 4),
        "pixel_shift": 10,
        "filters": (1, 1),
        "glitch_chance": 0.25,
        "rotation": [0, 0, 90],
        "coverage": 0.40,
    },

    "mid": {
        "cuts": (10, 22),
        "size": (0.10, 0.55),
        "offset": 55,
        "stripes": (2, 8),
        "pixel_shift": 25,
        "filters": (1, 2),
        "glitch_chance": 0.55,
        "rotation": [0, 90, 180, 270],
        "coverage": 0.60,
    },

    "hard": {
        "cuts": (18, 35),
        "size": (0.05, 0.65),
        "offset": 100,
        "stripes": (4, 12),
        "pixel_shift": 60,
        "filters": (1, 2),
        "glitch_chance": 0.85,
        "rotation": [0, 90, 180, 270],
        "coverage": 0.75,
    },

    "let it happen !": {
        "cuts": (8, 40),
        "size": (0.05, 0.75),
        "offset": 130,
        "stripes": (2, 15),
        "pixel_shift": 90,
        "filters": (1, 3),
        "glitch_chance": 0.9,
        "rotation": [0, 90, 180, 270],
        "coverage": 0.85,
    },

    # Same strength as "mid", but YOU pick the filters (see section 13)
    "choose your filters": {
        "cuts": (10, 22),
        "size": (0.10, 0.55),
        "offset": 55,
        "stripes": (2, 8),
        "pixel_shift": 25,
        "filters": (1, 2),
        "glitch_chance": 0.55,
        "rotation": [0, 90, 180, 270],
        "coverage": 0.60,
    }
}


# All the filters you can pick in mode 5.
# Filters marked "2 images" mix two of your pictures:
# they need at least 2 images in IMAGE_PATHS.
ALL_FILTERS = [
    ("BLUR", "soft blur"),
    ("SHARPEN", "sharper details"),
    ("DETAIL", "more texture"),
    ("CONTRAST", "stronger contrast"),
    ("AUTOCONTRAST", "auto levels"),
    ("POSTERIZE", "fewer colors, poster look"),
    ("SOLARIZE", "partly inverted colors"),
    ("EMBOSS", "relief, grey metal look"),
    ("CONTOUR", "pencil outlines"),
    ("FIND_EDGES", "only the edges, neon on black"),
    ("INVERT", "negative"),
    ("GRAYSCALE", "black and white"),
    ("DIFFERENCE", "2 images - difference of two pictures"),
    ("MULTIPLY", "2 images - darkens by mixing two pictures"),
    ("SCREEN", "2 images - lightens by mixing two pictures"),
    ("BLEND", "2 images - see-through mix of two pictures"),
]

TWO_IMAGE_FILTERS = {"DIFFERENCE", "MULTIPLY", "SCREEN", "BLEND"}

# Filters that change the image a lot: only one of them per cut,
# and never at full strength, so the result stays readable.
HEAVY_FILTERS = {
    "INVERT", "FIND_EDGES", "CONTOUR",
    "SOLARIZE", "EMBOSS", "DIFFERENCE"
}


# ==========================================
# 4. FILTER GROUPS
# ==========================================

FILTER_GROUPS = {

    "cinematic": [
        "CONTRAST", "SHARPEN", "DETAIL", "BLUR"
    ],

    "dream": [
        "EMBOSS", "BLUR", "SOLARIZE"
    ],

    "graphic": [
        "FIND_EDGES", "POSTERIZE", "AUTOCONTRAST"
    ],

    "darkroom": [
        "INVERT", "CONTOUR", "EMBOSS"
    ],

    "color": [
        "SOLARIZE", "POSTERIZE", "AUTOCONTRAST"
    ]
}


# ==========================================
# 5. FILTER ENGINE
# ==========================================

def random_patch(size, avoid):
    # A random piece of ANOTHER image, same size as the region
    others = [img for img in images if img is not avoid] or images
    other = random.choice(others)

    w = min(size[0], W)
    h = min(size[1], H)

    x = random.randint(0, W - w)
    y = random.randint(0, H - h)

    return other.crop((x, y, x + w, y + h)).resize(size)


def apply_filter(region, name, source=None):

    if name in TWO_IMAGE_FILTERS:

        patch = random_patch(region.size, source)

        if name == "DIFFERENCE":
            return ImageChops.difference(region, patch)
        if name == "MULTIPLY":
            return ImageChops.multiply(region, patch)
        if name == "SCREEN":
            return ImageChops.screen(region, patch)
        if name == "BLEND":
            return Image.blend(region, patch, random.uniform(0.3, 0.6))

    if name == "GRAYSCALE":
        return ImageOps.grayscale(region).convert("RGB")

    if name == "EMBOSS":
        return region.filter(ImageFilter.EMBOSS)

    elif name == "FIND_EDGES":
        return region.filter(ImageFilter.FIND_EDGES)

    elif name == "SHARPEN":
        return region.filter(ImageFilter.SHARPEN)

    elif name == "BLUR":
        return region.filter(ImageFilter.GaussianBlur(1.5))

    elif name == "CONTOUR":
        return region.filter(ImageFilter.CONTOUR)

    elif name == "DETAIL":
        return region.filter(ImageFilter.DETAIL)

    elif name == "POSTERIZE":
        return ImageOps.posterize(
            region, random.randint(3, 5)
        )

    elif name == "INVERT":
        return ImageOps.invert(region)

    elif name == "SOLARIZE":
        return ImageOps.solarize(
            region, random.randint(100, 190)
        )

    elif name == "AUTOCONTRAST":
        return ImageOps.autocontrast(region, cutoff=2)

    elif name == "CONTRAST":
        return ImageEnhance.Contrast(region).enhance(
            random.uniform(1.1, 1.5)
        )

    return region


def filter_engine(region, settings, source=None):

    # Mode 5: the filters picked by the user. Other modes: a random group.
    if settings.get("custom_filters"):
        pool = settings["custom_filters"]
    else:
        group_name = random.choice(list(FILTER_GROUPS.keys()))
        pool = FILTER_GROUPS[group_name]

    amount = random.randint(*settings["filters"])

    chosen = random.sample(pool, min(amount, len(pool)))

    # Never stack two heavy filters on the same cut
    heavy_used = False

    for effect in chosen:

        if effect in HEAVY_FILTERS:
            if heavy_used:
                continue
            heavy_used = True

        filtered = apply_filter(region, effect, source)

        # Heavy filters are mixed with the cut, never 100 %
        if effect in HEAVY_FILTERS:
            region = Image.blend(
                region, filtered, random.uniform(0.55, 0.9)
            )
        else:
            region = filtered

    return region


def scaled(value):
    # The settings are made for a 1000 px wide image:
    # on a small or huge image, moves stay in proportion
    return max(2, int(value * max(W, H) / 1000))


# ==========================================
# 6. NEW BOX
# ==========================================

def newBox(
    canvas,
    boxL, boxT, boxR, boxB,
    rotate_degree, posX, posY,
    settings
):

    source = random.choice(images)

    boxL = max(0, min(boxL, W - 1))
    boxT = max(0, min(boxT, H - 1))
    boxR = max(boxL + 1, min(boxR, W))
    boxB = max(boxT + 1, min(boxB, H))

    region = source.crop(
        (boxL, boxT, boxR, boxB)
    )

    if rotate_degree == -1:
        rotate_degree = random.choice(
            settings["rotation"]
        )

    # A 90/270 rotation swaps width and height:
    # if the cut would not fit in the image anymore, flip it instead
    if rotate_degree in (90, 270) and (
        region.height > W or region.width > H
    ):
        rotate_degree = 180

    if rotate_degree in (90, 180, 270):
        region = region.transpose(
            getattr(
                Image.Transpose,
                f"ROTATE_{rotate_degree}"
            )
        )

    region = filter_engine(region, settings, source)

    offset = scaled(settings["offset"])

    posX += random.randint(-offset, offset)
    posY += random.randint(-offset, offset)

    # Keep cut inside canvas
    posX = max(0, min(posX, W - region.width))
    posY = max(0, min(posY, H - region.height))

    canvas = canvas.copy()
    canvas.paste(region, (posX, posY))

    return canvas


# ==========================================
# 7. PIXEL SHIFT
# ==========================================

def pixel_shift(im, settings):

    result = im.copy()

    amount = random.randint(1, 5)

    for _ in range(amount):

        y = random.randint(0, H - 1)
        height = random.randint(2, max(3, H // 35))

        y2 = min(H, y + height)

        strip = im.crop((0, y, W, y2))

        shift = random.randint(
            -scaled(settings["pixel_shift"]),
            scaled(settings["pixel_shift"])
        )

        result.paste(strip, (shift, y))

    return result


# ==========================================
# 8. RGB GLITCH
# ==========================================

def rgb_glitch(im, settings):

    r, g, b = im.split()

    # Color split stays thin, even in the strongest modes
    shift = random.randint(
        2, max(2, scaled(settings["pixel_shift"]) // 3)
    )

    r = ImageChops.offset(r, shift, 0)
    b = ImageChops.offset(b, -shift, 0)

    return Image.merge("RGB", (r, g, b))


# ==========================================
# 9. SCANLINES
# ==========================================

def scanlines(im, settings):

    overlay = Image.new("RGB", im.size, (0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    # Mask: only the stripes are changed, not the whole image
    mask = Image.new("L", im.size, 0)
    draw_mask = ImageDraw.Draw(mask)

    amount = random.randint(*settings["stripes"])

    for _ in range(amount):

        y = random.randint(0, H - 1)
        height = random.randint(1, max(2, H // 150))

        color = random.choice([
            (20, 20, 20),
            (230, 230, 230),
            (40, 100, 180),
        ])

        draw.rectangle(
            (0, y, W, min(H, y + height)),
            fill=color
        )

        draw_mask.rectangle(
            (0, y, W, min(H, y + height)),
            fill=int(255 * 0.35)
        )

    return Image.composite(overlay, im, mask)


# ==========================================
# 10. GENERATE CUTS
# ==========================================

def generate_cuts(canvas, settings):

    n = random.randint(*settings["cuts"])

    # Small map of what is already covered (1 pixel = 8 real pixels),
    # to always keep part of the original image visible
    covered = Image.new("L", (max(1, W // 8), max(1, H // 8)), 0)
    draw_covered = ImageDraw.Draw(covered)

    for i in range(n):

        if ImageStat.Stat(covered).mean[0] / 255 >= settings["coverage"]:
            break

        min_size, max_size = settings["size"]

        width = random.randint(
            max(2, int(W * min_size)),
            max(2, int(W * max_size))
        )

        height = random.randint(
            max(2, int(H * min_size)),
            max(2, int(H * max_size))
        )

        x = random.randint(0, W - width)
        y = random.randint(0, H - height)

        posX = x
        posY = y

        draw_covered.rectangle(
            (x // 8, y // 8, (x + width) // 8, (y + height) // 8),
            fill=255
        )

        canvas = newBox(
            canvas,
            x, y,
            x + width, y + height,
            -1,
            posX, posY,
            settings
        )

    return canvas


# ==========================================
# 11. VISUAL PROTECTION
# ==========================================

def preserve_original(im):

    return Image.blend(
        im,
        original_image,
        ORIGINAL_OPACITY
    )


def control_brightness(im):

    brightness = ImageStat.Stat(im).mean

    average = sum(brightness) / 3

    if average < MIN_BRIGHTNESS:

        factor = MIN_BRIGHTNESS / max(average, 1)

        im = ImageEnhance.Brightness(im).enhance(
            min(factor, 1.8)
        )

    elif average > MAX_BRIGHTNESS:

        factor = MAX_BRIGHTNESS / average

        im = ImageEnhance.Brightness(im).enhance(
            factor
        )

    return im


# ==========================================
# 12. COMPLETE GENERATOR
# ==========================================

def generate_image(settings, seed):

    random.seed(seed)

    canvas = original_image.copy()

    # Generate cuts
    canvas = generate_cuts(canvas, settings)

    # Pixel shift
    if random.random() < settings["glitch_chance"]:
        canvas = pixel_shift(canvas, settings)

    # RGB separation
    if random.random() < settings["glitch_chance"]:
        canvas = rgb_glitch(canvas, settings)

    # Scanlines
    if random.random() < settings["glitch_chance"]:
        canvas = scanlines(canvas, settings)

    # Restore original colors
    canvas = preserve_original(canvas)

    # Brightness protection
    canvas = control_brightness(canvas)

    # Final contrast
    canvas = ImageEnhance.Contrast(
        canvas
    ).enhance(1.05)

    return canvas



# ==========================================
# 13. USER SETTINGS
# ==========================================

while True:

    print("\n========== GLITCH ART ==========")
    print("1 - Soft")
    print("2 - Mid")
    print("3 - Hard")
    print("4 - Let it happen !")
    print("5 - Choose your filters")

    mode_name = input("\nChoose your mode: ").strip().lower()

    choices = {
        "1": "soft",
        "2": "mid",
        "3": "hard",
        "4": "let it happen !",
        "5": "choose your filters",
        "choose your filters": "choose your filters",
        "soft": "soft",
        "mid": "mid",
        "hard": "hard",
        "let it happen": "let it happen !",
        "let it happen !": "let it happen !"
    }

    if mode_name in choices:
        mode_name = choices[mode_name]
        print(f"\nSelected mode: {mode_name.upper()}")
        break

    print("\nInvalid choice! Please choose 1, 2, 3, 4 or 5.")


if mode_name == "choose your filters":

    print("\n========== FILTERS ==========")
    for i, (name, desc) in enumerate(ALL_FILTERS, start=1):
        print(f"{i:>2} - {name:<12} {desc}")

    print(
        "\nPick one or more filters, separated by spaces (e.g. 1 6 10)."
        "\nFilters marked '2 images' need at least 2 images in IMAGE_PATHS."
    )

    while True:

        answer = input("\nYour filters: ").replace(",", " ").split()

        try:
            numbers = sorted({int(a) for a in answer})
        except ValueError:
            print("Only numbers, separated by spaces.")
            continue

        if not numbers or any(n < 1 or n > len(ALL_FILTERS) for n in numbers):
            print(f"Choose numbers between 1 and {len(ALL_FILTERS)}.")
            continue

        custom = [ALL_FILTERS[n - 1][0] for n in numbers]

        need_two = [f for f in custom if f in TWO_IMAGE_FILTERS]

        if need_two and len(images) < 2:
            print(
                f"{', '.join(need_two)} need at least 2 images: "
                "add another image in IMAGE_PATHS, or pick other filters."
            )
            continue

        print(f"\nSelected filters: {', '.join(custom)}")
        break


while True:

    try:
        number_images = int(
            input("\nHow many images do you want to generate? ")
        )

        if number_images > 0:
            break

        print("Enter a number greater than zero.")

    except ValueError:
        print("Please enter a valid number.")


while True:

    seed_input = input(
        "\nEnter a seed (or press Enter for random seeds): "
    ).strip()

    if seed_input == "":
        fixed_seed = None
        break

    try:
        fixed_seed = int(seed_input)

        if 0 <= fixed_seed <= 999999:
            break

        print("Seed must be between 0 and 999999.")

    except ValueError:
        print("Please enter a valid integer.")

# ==========================================
# 14. GENERATE MULTIPLE IMAGES
# ==========================================

settings = dict(MODES[mode_name])

if mode_name == "choose your filters":
    settings["custom_filters"] = custom
    settings["filters"] = (1, min(2, len(custom)))

for i in range(number_images):

    if fixed_seed is None:
        seed = random.randint(0, 999999)
    else:
        seed = fixed_seed + i

    print(
        f"\nGenerating image {i + 1}/{number_images}"
    )

    print(f"Mode: {mode_name}")
    print(f"Seed: {seed}")

    result = generate_image(settings, seed)

    safe_mode = mode_name.replace(" ", "_").replace("!", "")

    output = f"Your_glitched_images/glitch_{safe_mode}_{seed}.png"

    result.save(output)

    print(f"Saved: {output}")

    result.show()

print("\nAll images generated successfully!")

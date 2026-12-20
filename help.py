from PIL import Image, ImageFilter, ImageOps, ImageChops
import random

image = Image.open("lapeace.jpg").convert("RGB")
image2 = Image.open("tsuntsun.webp").convert("RGB")

# Make both images the same size
image2 = image2.resize(image.size)


# ==========================
# 1. IMAGE TRANSFORMATIONS
# ==========================

# Horizontal flip
image = image.transpose(Image.Transpose.FLIP_LEFT_RIGHT)

# Vertical flip
image = image.transpose(Image.Transpose.FLIP_TOP_BOTTOM)

# Rotation
image = image.transpose(Image.Transpose.ROTATE_90)

# Resize
image = image.resize((800, 600))

# Mirror
image = ImageOps.mirror(image)

# Flip
image = ImageOps.flip(image)


# ==========================
# 2. COLOR EFFECTS
# ==========================

# Invert colors
image = ImageOps.invert(image)

# Grayscale
image = ImageOps.grayscale(image).convert("RGB")

# Posterize
image = ImageOps.posterize(image, 3)

# Solarize
image = ImageOps.solarize(image, threshold=128)

# Autocontrast
image = ImageOps.autocontrast(image)

# Colorize (requires grayscale)
gray = ImageOps.grayscale(image)
image = ImageOps.colorize(gray, black="blue", white="red").convert("RGB")


# ==========================
# 3. IMAGE FILTERS
# ==========================

# Blur
image = image.filter(ImageFilter.BLUR)

# Sharpen
image = image.filter(ImageFilter.SHARPEN)

# Contour
image = image.filter(ImageFilter.CONTOUR)

# Edge enhancement
image = image.filter(ImageFilter.EDGE_ENHANCE)

# Emboss
image = image.filter(ImageFilter.EMBOSS)

# Find edges
image = image.filter(ImageFilter.FIND_EDGES)

# Detail
image = image.filter(ImageFilter.DETAIL)


# ==========================
# 4. IMAGE MIXING
# ==========================

# Apply another effect to image2
image2 = image2.filter(ImageFilter.FIND_EDGES)

# Add images
result = ImageChops.add(image, image2)

# Subtract images
result = ImageChops.subtract(image, image2)

# Difference
result = ImageChops.difference(image, image2)

# Multiply
result = ImageChops.multiply(image, image2)

# Screen
result = ImageChops.screen(image, image2)

# Blend
result = ImageChops.blend(image, image2, random.uniform(0.2, 0.8))


# ==========================
# 5. DISPLAY RESULT
# ==========================

result.show()

# Save result
result.save("glitch_art.png")
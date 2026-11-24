import colorsys
import os
import random
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor

from PIL import Image, ImageDraw, ImageFont


# ============================================================
# CONFIGURATION
# ============================================================

# Source folder
SOURCE_DIR = r"C:\Users\ADMIN\Downloads"

# Output folder
OUT_DIR = os.path.join(SOURCE_DIR, "processed")

# Phone number
PHONE = "0358 965 708"

# Number of concurrent workers
MAX_WORKERS = 4

# Show image number
SHOW_IMAGE_NUMBER = True

# Image number prefix
NUMBER_PREFIX = ""

# Number position
# top-left, top-right, bottom-left, bottom-right
NUMBER_POSITION = "top-left"

# Phone position
# bottom-center, top-center
PHONE_POSITION = "bottom-center"

# Font files for Windows 10
BOLD_FONTS = [
    r"C:\Windows\Fonts\arialbd.ttf",
    r"C:\Windows\Fonts\calibrib.ttf",
]

# Text padding
TEXT_PADDING = 20

# Output image quality
JPEG_QUALITY = 95

# Supported image extensions
SUPPORTED_EXTENSIONS = (
    ".jpg",
    ".jpeg",
    ".png",
    ".webp",
    ".bmp",
)


# ============================================================
# FONT
# ============================================================

def load_font(size):
    for font_path in BOLD_FONTS:
        try:
            return ImageFont.truetype(font_path, size)
        except OSError:
            continue

    return ImageFont.load_default()


# ============================================================
# RANDOM DARK COLOR
# ============================================================

def random_dark_color():
    h = random.random()

    r, g, b = colorsys.hsv_to_rgb(
        h,
        random.uniform(0.6, 0.9),
        random.uniform(0.35, 0.55)
    )

    return (
        int(r * 255),
        int(g * 255),
        int(b * 255)
    )


# ============================================================
# DRAW TEXT WITH BACKGROUND
# ============================================================

def draw_text_with_background(
    draw,
    text,
    font,
    x,
    y,
    bg_color,
    padding=12,
    radius=12
):
    bbox = draw.textbbox((0, 0), text, font=font)

    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    box_width = text_width + padding * 2
    box_height = text_height + padding * 2

    draw.rounded_rectangle(
        (
            x,
            y,
            x + box_width,
            y + box_height
        ),
        radius=radius,
        fill=bg_color
    )

    draw.text(
        (
            x + padding - bbox[0],
            y + padding - bbox[1]
        ),
        text,
        font=font,
        fill=(255, 255, 255)
    )

    return box_width, box_height


# ============================================================
# ADD IMAGE NUMBER
# ============================================================

def add_image_number(
    draw,
    image_width,
    image_height,
    number,
    font,
    bg_color
):
    if not SHOW_IMAGE_NUMBER:
        return

    text = f"{NUMBER_PREFIX}{number:02d}"

    bbox = draw.textbbox(
        (0, 0),
        text,
        font=font
    )

    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    padding = 12

    box_width = text_width + padding * 2
    box_height = text_height + padding * 2

    if NUMBER_POSITION == "top-left":
        x = TEXT_PADDING
        y = TEXT_PADDING

    elif NUMBER_POSITION == "top-right":
        x = image_width - box_width - TEXT_PADDING
        y = TEXT_PADDING

    elif NUMBER_POSITION == "bottom-left":
        x = TEXT_PADDING
        y = image_height - box_height - TEXT_PADDING

    elif NUMBER_POSITION == "bottom-right":
        x = image_width - box_width - TEXT_PADDING
        y = image_height - box_height - TEXT_PADDING

    else:
        x = TEXT_PADDING
        y = TEXT_PADDING

    draw_text_with_background(
        draw=draw,
        text=text,
        font=font,
        x=x,
        y=y,
        bg_color=bg_color,
        padding=padding,
        radius=12
    )


# ============================================================
# ADD PHONE NUMBER
# ============================================================

def add_phone(image, phone, bg_color):
    draw = ImageDraw.Draw(image)

    width, height = image.size

    font_size = max(18, width // 24)
    font = load_font(font_size)

    bbox = draw.textbbox(
        (0, 0),
        phone,
        font=font
    )

    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    padding_x = int(text_height * 0.6)
    padding_y = int(text_height * 0.45)

    box_width = text_width + padding_x * 2
    box_height = text_height + padding_y * 2

    if PHONE_POSITION == "bottom-center":
        x = (width - box_width) // 2
        y = height - box_height - max(10, height // 25)

    elif PHONE_POSITION == "top-center":
        x = (width - box_width) // 2
        y = max(10, height // 25)

    else:
        x = (width - box_width) // 2
        y = height - box_height - max(10, height // 25)

    draw.rounded_rectangle(
        (
            x,
            y,
            x + box_width,
            y + box_height
        ),
        radius=box_height // 4,
        fill=bg_color
    )

    draw.text(
        (
            x + padding_x - bbox[0],
            y + padding_y - bbox[1]
        ),
        phone,
        font=font,
        fill=(255, 255, 255),
        stroke_width=max(1, text_height // 25),
        stroke_fill=(255, 255, 255)
    )


# ============================================================
# PROCESS IMAGE
# ============================================================

def process_image(image, number, bg_color):
    draw = ImageDraw.Draw(image)

    width, height = image.size

    number_font = load_font(
        max(20, width // 30)
    )

    # Add image number
    add_image_number(
        draw=draw,
        image_width=width,
        image_height=height,
        number=number,
        font=number_font,
        bg_color=bg_color
    )

    # Add phone number
    add_phone(
        image=image,
        phone=PHONE,
        bg_color=bg_color
    )

    return image


# ============================================================
# FIND ALL IMAGES
# ============================================================

def find_images():
    images = []

    for filename in os.listdir(SOURCE_DIR):

        file_path = os.path.join(
            SOURCE_DIR,
            filename
        )

        # Skip folders
        if not os.path.isfile(file_path):
            continue

        # Check extension
        if filename.lower().endswith(SUPPORTED_EXTENSIONS):
            images.append(file_path)

    # Sort by filename
    images.sort(key=lambda path: os.path.basename(path).lower())

    return images


# ============================================================
# PROCESS SINGLE IMAGE
# ============================================================

def process_file(
    image_path,
    image_number,
    output_folder,
    bg_color
):
    try:
        original_filename = os.path.basename(image_path)

        print(f"[PROCESSING] {original_filename}")

        # Load original image
        image = Image.open(image_path).convert("RGB")

        # Add image number and phone
        image = process_image(
            image=image,
            number=image_number,
            bg_color=bg_color
        )

        # Output filename
        output_filename = f"{image_number:02d}.jpg"

        output_path = os.path.join(
            output_folder,
            output_filename
        )

        # Save processed image
        image.save(
            output_path,
            format="JPEG",
            quality=JPEG_QUALITY,
            optimize=True
        )

        print(
            f"[SUCCESS] {original_filename} "
            f"-> {output_filename}"
        )

        return True

    except Exception as e:
        print(
            f"[ERROR] {image_path}\n"
            f"        {e}"
        )

        return False


# ============================================================
# MAIN
# ============================================================

def main():

    # Create timestamp folder
    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H-%M-%S"
    )

    output_folder = os.path.join(
        OUT_DIR,
        timestamp
    )

    os.makedirs(
        output_folder,
        exist_ok=True
    )

    # Find all images automatically
    images = find_images()

    if not images:
        print("[WARNING] No images found.")
        print(f"Folder: {SOURCE_DIR}")
        return

    # Random background color
    bg_color = random_dark_color()

    total_images = len(images)

    print("=" * 60)
    print("WINDOWS IMAGE PROCESSOR")
    print("=" * 60)

    print(f"Source       : {SOURCE_DIR}")
    print(f"Total images : {total_images}")
    print(f"Phone       : {PHONE}")
    print(f"Output      : {output_folder}")
    print("=" * 60)

    # Process images concurrently
    with ThreadPoolExecutor(
        max_workers=MAX_WORKERS
    ) as executor:

        futures = []

        for index, image_path in enumerate(images, start=1):

            future = executor.submit(
                process_file,
                image_path,
                index,
                output_folder,
                bg_color
            )

            futures.append(future)

        results = [
            future.result()
            for future in futures
        ]

    successful = sum(results)
    failed = total_images - successful

    # Summary
    print("\n" + "=" * 60)
    print("PROCESSING COMPLETE")
    print("=" * 60)

    print(f"Total      : {total_images}")
    print(f"Successful  : {successful}")
    print(f"Failed     : {failed}")
    print(f"Output     : {output_folder}")
    print("=" * 60)


# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":
    main()
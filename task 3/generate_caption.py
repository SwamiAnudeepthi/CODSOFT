from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import torch


# ============================================
# LOAD MODEL
# ============================================

print("Loading AI Model...\n")

processor = BlipProcessor.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

model = BlipForConditionalGeneration.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

print("Model Loaded Successfully")


# ============================================
# LOAD IMAGE
# ============================================

image_path = "input.jpg"

image = Image.open(image_path).convert("RGB")


# ============================================
# GENERATE CAPTION
# ============================================

print("\nGenerating Caption...\n")

inputs = processor(
    images=image,
    return_tensors="pt"
)

output = model.generate(
    **inputs,
    max_length=30
)

caption = processor.decode(
    output[0],
    skip_special_tokens=True
)

remove_words = [
    "royalty image",
    "royalty footage",
    "stock photo",
    "shutterstock",
    "getty images",
    "- stock image"
]

for word in remove_words:
    caption = caption.replace(word, "")

caption = caption.strip()

print("Generated Caption:\n")

print(caption)
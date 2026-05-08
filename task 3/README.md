# AI Image Caption Generator

## Overview

This project is an AI-based Image Caption Generator developed using Python and deep learning techniques.

The system automatically generates meaningful captions for images using a pretrained BLIP transformer model. The AI model analyzes the image content and generates human-readable captions automatically.

This project demonstrates Artificial Intelligence concepts, image processing, deep learning, transformer models, and Natural Language Processing techniques.

---

## Features

- Automatic image caption generation
- Deep learning-based image understanding
- Transformer-based AI model
- Supports custom input images
- Fast and accurate caption prediction
- Simple and user-friendly implementation
- AI-powered caption generation
- Professional project structure

---

## Technologies Used

- Python
- TensorFlow
- PyTorch
- Transformers
- HuggingFace
- Pillow (PIL)

---

## Project Structure

```text
Task2_Image_Captioning/
│
├── captions.txt
├── preprocess.py
├── extract_features.py
├── train_model.py
├── caption_model.keras
├── tokenizer.pkl
├── features.pkl
├── generate_caption.py
├── input.jpg
├── requirements.txt
├── README.md
└── output_screenshots/

---

## Dataset

This project uses the Flickr8k image captioning dataset for training and testing purposes.

The dataset contains images along with corresponding text captions used for training the AI model.

Due to large file size and GitHub upload limitations, the complete dataset images are not uploaded to this repository.

## Note

Large model files such as 'captions.txt' , `caption_model.keras` and extracted feature files(features.pkl) are not uploaded to GitHub due to file size limitations.

Dataset Source:

## Flickr8k Dataset
https://www.kaggle.com/datasets/nunenuh/flickr8k

---

## Installation

Install the required packages:

pip install tensorflow torch transformers pillow
Run the Project
python generate_caption.py
Project Workflow
Load the pretrained BLIP model
Process the input image
Extract image features
Generate caption using AI model
Display the generated caption
AI Model

This project uses the pretrained BLIP image captioning model from HuggingFace.

The model analyzes image content and generates meaningful natural language captions automatically.

Sample Input
Input Image:
input.jpg


Sample Output
Generated Caption:
A teacher is talking to his students in the library.
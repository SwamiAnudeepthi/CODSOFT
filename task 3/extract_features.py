from tensorflow.keras.applications.resnet50 import ResNet50, preprocess_input
from tensorflow.keras.preprocessing.image import load_img, img_to_array
from tensorflow.keras.models import Model

import numpy as np
import os
import pickle

# Load ResNet
base_model = ResNet50(weights='imagenet')

model = Model(
    inputs=base_model.inputs,
    outputs=base_model.layers[-2].output
)

# Extract features
def extract_feature(image_path):

    img = load_img(image_path, target_size=(224,224))

    arr = img_to_array(img)

    arr = np.expand_dims(arr, axis=0)

    arr = preprocess_input(arr)

    feature = model.predict(arr, verbose=0)

    return feature


features = {}

folder = "images"

for image_name in os.listdir(folder):

    path = os.path.join(folder, image_name)

    feature = extract_feature(path)

    features[image_name] = feature

    print("Processed:", image_name)

# Save features
pickle.dump(features, open("features.pkl", "wb"))

print("Feature Extraction Completed")
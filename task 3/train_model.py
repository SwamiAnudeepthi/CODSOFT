import pickle
import string
import numpy as np

from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences

from tensorflow.keras.layers import Input
from tensorflow.keras.layers import Dense
from tensorflow.keras.layers import LSTM
from tensorflow.keras.layers import Embedding
from tensorflow.keras.layers import Dropout
from tensorflow.keras.layers import add

from tensorflow.keras.models import Model

from tensorflow.keras.utils import to_categorical


# =========================================================
# LOAD CAPTIONS
# =========================================================

def load_captions(filename):

    mapping = {}

    with open(filename, 'r', encoding='utf-8') as file:

        lines = file.readlines()

    for line in lines:

        parts = line.strip().split('|')

        if len(parts) < 3:
            continue

        image_id = parts[0]

        caption = parts[2]

        if image_id not in mapping:
            mapping[image_id] = []

        mapping[image_id].append(caption)

    return mapping


# =========================================================
# CLEAN CAPTIONS
# =========================================================

def clean_captions(data):

    table = str.maketrans('', '', string.punctuation)

    for key, captions in data.items():

        cleaned_captions = []

        for caption in captions:

            caption = caption.lower()

            caption = caption.translate(table)

            caption = caption.strip()

            caption = "startseq " + caption + " endseq"

            cleaned_captions.append(caption)

        data[key] = cleaned_captions


# =========================================================
# LOAD DATA
# =========================================================

captions_data = load_captions("captions.txt")

clean_captions(captions_data)

print("Captions Loaded Successfully")


# =========================================================
# USE 1000 IMAGES
# =========================================================

image_keys = list(captions_data.keys())[:8000]

print("Using Images:", len(image_keys))


# =========================================================
# TOKENIZER
# =========================================================

all_captions = []

for key in image_keys:

    all_captions.extend(captions_data[key])

tokenizer = Tokenizer(num_words=5000)

tokenizer.fit_on_texts(all_captions)

vocab_size = len(tokenizer.word_index) + 1

print("Vocabulary Size:", vocab_size)


# =========================================================
# MAX CAPTION LENGTH
# =========================================================

max_length = max(len(caption.split()) for caption in all_captions)

print("Maximum Caption Length:", max_length)


# =========================================================
# LOAD FEATURES
# =========================================================

features = pickle.load(open("features.pkl", "rb"))

print("Features Loaded Successfully")


# =========================================================
# BUILD MODEL
# =========================================================

# IMAGE FEATURE MODEL

inputs1 = Input(shape=(2048,))

fe1 = Dropout(0.5)(inputs1)

fe2 = Dense(256, activation='relu')(fe1)


# TEXT SEQUENCE MODEL

inputs2 = Input(shape=(max_length,))

se1 = Embedding(
    vocab_size,
    256,
    mask_zero=False
)(inputs2)

se2 = Dropout(0.5)(se1)

se3 = LSTM(256)(se2)


# DECODER MODEL

decoder1 = add([fe2, se3])

decoder2 = Dense(256, activation='relu')(decoder1)

outputs = Dense(
    vocab_size,
    activation='softmax'
)(decoder2)


# FINAL MODEL

model = Model(
    inputs=[inputs1, inputs2],
    outputs=outputs
)

model.compile(
    loss='categorical_crossentropy',
    optimizer='adamax'
)

print(model.summary())


# =========================================================
# DATA GENERATOR
# =========================================================

def data_generator():

    while True:

        for image_id in image_keys:

            if image_id not in features:
                continue

            feature = features[image_id]

            feature = np.squeeze(feature)

            captions = captions_data[image_id]

            for caption in captions:

                sequence = tokenizer.texts_to_sequences([caption])[0]

                for i in range(1, len(sequence)):

                    input_sequence = sequence[:i]

                    output_word = sequence[i]

                    input_sequence = pad_sequences(
                        [input_sequence],
                        maxlen=max_length
                    )[0]

                    output_word = to_categorical(
                        output_word,
                        num_classes=vocab_size
                    )

                    X1 = np.array([feature])

                    X2 = np.array([input_sequence])

                    y = np.array([output_word])

                    yield ((X1, X2), y)


# =========================================================
# TRAIN MODEL
# =========================================================

steps = 3000

model.fit(
    data_generator(),
    steps_per_epoch=steps,
    epochs=10,
    verbose=1
)

print("Training Completed")


# =========================================================
# SAVE MODEL
# =========================================================

model.save("caption_model.keras")

print("Model Saved Successfully")


pickle.dump(
    tokenizer,
    open("tokenizer.pkl", "wb")
)

print("Tokenizer Saved Successfully")
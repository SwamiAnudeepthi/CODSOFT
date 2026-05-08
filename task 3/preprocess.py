import string

# Load captions
def load_captions(filename):

    mapping = {}

    with open(filename, 'r', encoding='utf-8') as file:
        lines = file.readlines()

    for line in lines:

        parts = line.strip().split(',')

        if len(parts) < 2:
            continue

        image_id = parts[0]
        caption = parts[1]

        if image_id not in mapping:
            mapping[image_id] = []

        mapping[image_id].append(caption)

    return mapping


# Clean captions
def clean_captions(data):

    table = str.maketrans('', '', string.punctuation)

    for key, captions in data.items():

        for i in range(len(captions)):

            text = captions[i]

            text = text.lower()
            text = text.translate(table)

            text = 'startseq ' + text + ' endseq'

            captions[i] = text


captions_data = load_captions("captions.txt")

clean_captions(captions_data)

print("Total Images:", len(captions_data))
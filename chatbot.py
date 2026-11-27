import json
import pickle
import numpy as np

from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences


# --------------------------------------------------
# Load Intent Dataset
# --------------------------------------------------

with open(
    "data/intents.json",
    "r",
    encoding="utf-8"
) as file:
    intents_data = json.load(file)


# --------------------------------------------------
# Load Trained Model
# --------------------------------------------------

model = load_model(
    "models/chatbot_bilstm.keras"
)


# --------------------------------------------------
# Load Tokenizer
# --------------------------------------------------

with open(
    "models/tokenizer.pkl",
    "rb"
) as file:
    tokenizer = pickle.load(file)


# --------------------------------------------------
# Load Label Encoder
# --------------------------------------------------

with open(
    "models/label_encoder.pkl",
    "rb"
) as file:
    label_encoder = pickle.load(file)


# --------------------------------------------------
# Configuration
# --------------------------------------------------

MAX_SEQUENCE_LENGTH = 30


# --------------------------------------------------
# Get Response
# --------------------------------------------------

def get_response(user_input):

    # Convert input to lowercase
    user_input = user_input.lower().strip()

    # Convert text into sequence
    sequence = tokenizer.texts_to_sequences(
        [user_input]
    )

    # Pad sequence
    padded_sequence = pad_sequences(
        sequence,
        maxlen=MAX_SEQUENCE_LENGTH,
        padding="post",
        truncating="post"
    )

    # Predict intent
    prediction = model.predict(
        padded_sequence,
        verbose=0
    )

    # Get highest probability
    predicted_index = np.argmax(prediction[0])

    confidence = float(
        np.max(prediction[0])
    )

    # Convert prediction to intent name
    predicted_tag = label_encoder.inverse_transform(
        [predicted_index]
    )[0]

    # Find response
    for intent in intents_data["intents"]:

        if intent["tag"] == predicted_tag:

            responses = intent["responses"]

            # Select first response
            response = responses[0]

            return response, predicted_tag, confidence

    return (
        "Sorry, I could not understand your question.",
        "unknown",
        confidence
    )
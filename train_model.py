import json
import pickle
import numpy as np

from sklearn.preprocessing import LabelEncoder
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, Bidirectional, LSTM
from tensorflow.keras.layers import Dense, Dropout
from tensorflow.keras.optimizers import Adam

from sklearn.model_selection import train_test_split


# --------------------------------------------------
# 1. Load Dataset
# --------------------------------------------------

with open("data/intents.json", "r", encoding="utf-8") as file:
    data = json.load(file)

print("Dataset loaded successfully.")


# --------------------------------------------------
# 2. Prepare Training Data
# --------------------------------------------------

sentences = []
labels = []

for intent in data["intents"]:

    tag = intent["tag"]

    for pattern in intent["patterns"]:
        sentences.append(pattern.lower())
        labels.append(tag)

print("Total training sentences:", len(sentences))
print("Total intents:", len(set(labels)))


# --------------------------------------------------
# 3. Encode Labels
# --------------------------------------------------

label_encoder = LabelEncoder()

encoded_labels = label_encoder.fit_transform(labels)

num_classes = len(label_encoder.classes_)

print("Number of classes:", num_classes)


# --------------------------------------------------
# 4. Tokenization
# --------------------------------------------------

tokenizer = Tokenizer(
    num_words=5000,
    oov_token="<OOV>"
)

tokenizer.fit_on_texts(sentences)

sequences = tokenizer.texts_to_sequences(sentences)


# --------------------------------------------------
# 5. Padding
# --------------------------------------------------

MAX_SEQUENCE_LENGTH = 30

X = pad_sequences(
    sequences,
    maxlen=MAX_SEQUENCE_LENGTH,
    padding="post",
    truncating="post"
)

y = np.array(encoded_labels)


print("Input shape:", X.shape)
print("Output shape:", y.shape)


# --------------------------------------------------
# 6. Train-Test Split
# --------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))


# --------------------------------------------------
# 7. Build BiLSTM Model
# --------------------------------------------------

vocab_size = min(5000, len(tokenizer.word_index) + 1)

model = Sequential()


# Embedding Layer
model.add(
    Embedding(
        input_dim=vocab_size,
        output_dim=128,
        input_length=MAX_SEQUENCE_LENGTH
    )
)


# Bidirectional LSTM
model.add(
    Bidirectional(
        LSTM(
            128,
            return_sequences=True
        )
    )
)


# Dropout
model.add(
    Dropout(0.3)
)


# Second LSTM
model.add(
    Bidirectional(
        LSTM(64)
    )
)


# Dense Layer
model.add(
    Dense(
        64,
        activation="relu"
    )
)


# Dropout
model.add(
    Dropout(0.3)
)


# Output Layer
model.add(
    Dense(
        num_classes,
        activation="softmax"
    )
)


# --------------------------------------------------
# 8. Compile Model
# --------------------------------------------------

model.compile(
    optimizer=Adam(learning_rate=0.001),
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)


# --------------------------------------------------
# 9. Display Model
# --------------------------------------------------

model.summary()


# --------------------------------------------------
# 10. Train Model
# --------------------------------------------------

history = model.fit(
    X_train,
    y_train,
    validation_data=(X_test, y_test),
    epochs=30,
    batch_size=16,
    verbose=1
)


# --------------------------------------------------
# 11. Evaluate Model
# --------------------------------------------------

loss, accuracy = model.evaluate(
    X_test,
    y_test,
    verbose=0
)

print("\n--------------------------------")
print("MODEL EVALUATION")
print("--------------------------------")

print("Test Loss:", loss)
print("Test Accuracy:", accuracy)


# --------------------------------------------------
# 12. Create Models Folder
# --------------------------------------------------

import os

os.makedirs("models", exist_ok=True)


# --------------------------------------------------
# 13. Save Deep Learning Model
# --------------------------------------------------

model.save(
    "models/chatbot_bilstm.keras"
)

print("\nBiLSTM model saved successfully.")


# --------------------------------------------------
# 14. Save Tokenizer
# --------------------------------------------------

with open(
    "models/tokenizer.pkl",
    "wb"
) as file:

    pickle.dump(
        tokenizer,
        file
    )

print("Tokenizer saved successfully.")


# --------------------------------------------------
# 15. Save Label Encoder
# --------------------------------------------------

with open(
    "models/label_encoder.pkl",
    "wb"
) as file:

    pickle.dump(
        label_encoder,
        file
    )

print("Label encoder saved successfully.")


# --------------------------------------------------
# 16. Save Training Configuration
# --------------------------------------------------

config = {
    "max_sequence_length": MAX_SEQUENCE_LENGTH,
    "vocab_size": vocab_size,
    "num_classes": num_classes
}

with open(
    "models/config.pkl",
    "wb"
) as file:

    pickle.dump(
        config,
        file
    )

print("Configuration saved successfully.")

print("\n================================")
print("TRAINING COMPLETED SUCCESSFULLY")
print("================================")
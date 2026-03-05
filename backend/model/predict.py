import pickle
import os
import pandas as pd
from dotenv import load_dotenv

# Import the ML Model
load_dotenv()
MODEL_PATH = os.getenv("MODEL_PATH")
with open(MODEL_PATH, 'rb') as f:
    model = pickle.load(f)

MODEL_VERSION = os.getenv("MODEL_VERSION") # comes from MLflow model registry

# Gte class labels from model (important for matching probabailities to class names)
class_labels = model.classes_.tolist()

def predict_output(user_input: dict):
    input_df = pd.DataFrame([user_input])
    # predict the class
    predicted_class = model.predict(input_df)[0]
    # get probabilities of all classes
    probabilities = model.predict_proba(input_df)[0]
    confidence = max(probabilities)
    # create maapping {"class_name":"probability"}
    class_probs = dict(zip(class_labels, [round(p,4) for p in probabilities]))

    return {
        "predicted_category" : predicted_class,
        "confidence" : round(confidence, 4),
        "class_probabilities" : class_probs
    }
import pickle
import random
import datetime
import pandas as pd

# Load model & vectorizer
model = pickle.load(open("chatbot_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# Load dataset
df = pd.read_csv("dataset.csv")

def get_bot_response(user_input):
    vec = vectorizer.transform([user_input])
    tag = model.predict(vec)[0]

    # Get response by tag
    responses = df[df["tag"] == tag]["response"].tolist()
    reply = random.choice(responses)

    # Handle special cases
    if tag == "time":
        return "The current time is " + datetime.datetime.now().strftime("%I:%M %p")

    if tag == "date":
        return "Today's date is " + datetime.date.today().strftime("%B %d, %Y")

    return reply

import re
import string
import random
import numpy as np

from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ---------------- STOPWORDS ----------------
# Run once if needed:
# import nltk
# nltk.download('stopwords')

# Keep question words (important for follow-ups)
stop_words = set(stopwords.words("english")) - {
    "where", "when", "how", "what", "why", "who"
}


# ---------------- FIXED IDENTITY RESPONSES ----------------
identity_responses = {
    "who are you": "I’m a chatbot here to have friendly conversations with you 😊",
    "what is your name": "I don’t have a personal name, but you can call me Chatbot!",
    "where are you": "I’m right here chatting with you 🙂",
    "are you human": "No, I’m not human, but I enjoy chatting like one 😄"
}


# ---------------- TEXT PREPROCESSING ----------------
def preprocess(text):
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = text.translate(str.maketrans("", "", string.punctuation))
    tokens = text.split()
    tokens = [word for word in tokens if word not in stop_words]
    return " ".join(tokens)


# ---------------- LOAD CHATBOT DATA ----------------
def load_chatbot_data(file_path):
    questions = []
    answers = []

    with open(file_path, "r", encoding="utf-8") as file:
        lines = [line.rstrip() for line in file]

    i = 0
    while i < len(lines):
        if lines[i].strip() == "":
            i += 1
            continue

        question = preprocess(lines[i])
        i += 1

        response_list = []
        while i < len(lines) and lines[i].strip() != "":
            response_list.append(lines[i])
            i += 1

        if question and response_list:
            questions.append(question)
            answers.append(response_list)

    return questions, answers


# ---------------- TRAIN TF-IDF ----------------
def train_tfidf(questions):
    vectorizer = TfidfVectorizer(
        ngram_range=(1, 2),   # helps short inputs like "where"
        min_df=2
    )
    tfidf_matrix = vectorizer.fit_transform(questions)
    return vectorizer, tfidf_matrix


# ---------------- CLEAN RESPONSE ----------------
def clean_response(text):
    text = text.strip()
    if not text:
        return text
    return text[0].upper() + text[1:]


# ---------------- GENERATE RESPONSE ----------------
def get_response(user_input, vectorizer, tfidf_matrix, answers):
    raw_input = user_input.lower().strip()

    # 1️⃣ Fixed identity handling (prevents nonsense replies)
    if raw_input in identity_responses:
        return identity_responses[raw_input]

    processed_input = preprocess(user_input)

    # 2️⃣ Reject very short / single-word inputs safely
    if len(processed_input.split()) <= 1:
        return "Can you tell me a bit more about that?"

    # 3️⃣ TF-IDF matching
    user_vector = vectorizer.transform([processed_input])
    similarities = cosine_similarity(user_vector, tfidf_matrix)

    best_match_index = np.argmax(similarities)
    best_score = similarities[0][best_match_index]

    # 4️⃣ Confidence threshold
    if best_score >= 0.2:
        response = random.choice(answers[best_match_index])
        return clean_response(response)

    # 5️⃣ Safe fallback
    return "Hmm 🤔 Can you tell me a bit more?"


# ---------------- MAIN PROGRAM ----------------
if __name__ == "__main__":
    print("🤖 Chatbot starting...\n")

    questions, answers = load_chatbot_data("chatbot_data.txt")
    vectorizer, tfidf_matrix = train_tfidf(questions)

    print("✅ Chatbot ready! Type 'exit' to quit.\n")

    exit_conditions = ("exit", "quit", ":q", "bye")

    while True:
        user_input = input("You: ")

        if user_input.lower() in exit_conditions:
            print("Bot: Goodbye! 👋")
            break

        response = get_response(
            user_input,
            vectorizer,
            tfidf_matrix,
            answers
        )
        print("Bot:", response)

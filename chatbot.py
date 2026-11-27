
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

knowledge = [
    "Python is a programming language used for software and web development.",
    "AI stands for Artificial Intelligence. It enables machines to perform intelligent tasks.",
    "RAM is temporary memory used by a computer.",
    "CPU is the central processing unit of a computer.",
    "Machine learning allows computers to learn from data.",
    "Artificial intelligence enables machines to perform intelligent tasks.",
    "HTML is used to create web page structure.",
    "CSS is used to style web pages.",
    "A database stores and manages information.",
    "A computer network connects multiple computers.",
    "Deep learning uses neural networks to learn complex patterns."
]

vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform(knowledge)

print("AI Technical Support Chatbot")
print("Type 'exit' to stop.")

while True:
    question = input("\nYou: ")

    if question.lower() == "exit":
        print("Chatbot: Thank you!")
        break

    query = vectorizer.transform([question])
    scores = cosine_similarity(query, vectors)
    index = scores.argmax()

    if scores[0][index] < 0.15:
        print("Chatbot: Sorry, I don't have that information.")
    else:
        print("Chatbot:", knowledge[index])

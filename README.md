# AI-Based Technical Support Chatbot Using RAG

## Project Overview
This project is a simple AI-based technical support chatbot developed using Python. It answers basic technical questions using a predefined knowledge base.

## Objectives
- Develop a basic AI chatbot.
- Understand Natural Language Processing.
- Implement TF-IDF vectorization.
- Use cosine similarity to retrieve relevant answers.
- Demonstrate the basic retrieval concept of RAG.

## Technologies Used
- Python
- Natural Language Processing (NLP)
- Scikit-learn
- TF-IDF Vectorization
- Cosine Similarity

## Working Process
1. User enters a technical question.
2. The question is converted into numerical vectors using TF-IDF.
3. Cosine similarity compares the question with stored information.
4. The chatbot retrieves the most relevant answer.
5. The answer is displayed to the user.

## Installation

Install the required library:

```bash
pip install -r requirements.txt
```

## How to Run

```bash
python chatbot.py
```

## Sample Questions
- What is Python?
- What is RAM?
- What is Artificial Intelligence?
- What is Deep Learning?
- What is CSS?

## Future Enhancements
- Integrate an LLM.
- Add a web-based chatbot interface.
- Use a vector database.
- Implement advanced RAG techniques.

## Conclusion
This project demonstrates a basic retrieval-based technical support chatbot and introduces important concepts of NLP and information retrieval.
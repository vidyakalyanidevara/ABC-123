app.py
from flask import Flask, request, jsonify
from PyPDF2 import PdfReader
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(_name_)

#Load PDF and process text
def process_pdf(file):
    reader = PdfReader(file)
    text = ''
    for page in reader.pages:
        text += page.extract_text()
    return text

 # Tokenize and lemmatize text
def tokenize_text(text):
    tokens = word_tokenize(text)
    tokens = [token.lower() for token in tokens]
    tokens = [token for token in tokens if token.isalpha()]
    stop_words = set(stopwords.words('english'))
    tokens = [token for token in tokens if token not in stop_words]
    lemmatizer = WordNetLemmatizer()
    tokens = [lemmatizer.lemmatize(token) for token in tokens]
    return ' '.join(tokens)

Calculate similarity between question and text
def calculate_similarity(question, text):
    vectorizer = TfidfVectorizer()
    tfidf = vectorizer.fit_transform([question, text])
    similarity = cosine_similarity(tfidf[0:1], tfidf[1:2])
    return similarity[0][0]

Upload PDF endpoint
@app.route('/upload', methods=['POST'])
def upload_pdf():
    file = request.files['pdf']
    text = process_pdf(file)
    # Store text in database or cache
    return jsonify({'message': 'PDF uploaded successfully'})

Ask question endpoint
@app.route('/ask', methods=['POST'])
def ask_question():
    question = request.json['question']
    # Retrieve text from database or cache
    text = 'Sample text from PDF'  # Replace with actual text
    similarity = calculate_similarity(question, text)
    if similarity > 0.5:
        answer = 'The answer is in the PDF'
// script.js
const pdfUploadInput = document.getElementById('pdf-upload');
const uploadBtn = document.getElementById('upload-btn');
const questionInput = document.getElementById('question-input');
const askBtn = document.getElementById('ask-btn');
const chatLog = document.getElementById('chat-log');

uploadBtn.addEventListener('click', uploadPdf);
askBtn.addEventListener('click', askQuestion);

function uploadPdf() {
    const pdfFile = pdfUploadInput.files[0];
    const formData = new FormData();
    formData.append('pdf', pdfFile);

    fetch('/upload', {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => console.log(data))
    .catch(error => console.error(error));
}

function askQuestion() {
    const question = questionInput.value;

    fetch('/ask', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ question })
    })
    .then(response => response.json())
    .then(data => {
        const chatLogEntry = document.createElement('div');
        chatLogEntry.textContent = Q: ${question}\nA: ${data.answer};
        chatLog.appendChild(chatLogEntry);
    })
    .catch(error => console.error(error));
}
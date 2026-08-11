# 🌐 Multilingual LLM Flask Project

A Flask-based multilingual text generation and translation web application
that allows users to enter English text and either translate it into multiple
Indian and international languages or generate text using a language model.

## 📌 Project Overview

This project demonstrates how Large Language Model and NLP technologies can
be integrated into a simple web application using Flask.

The application provides a user-friendly interface where users can enter text
and select one of the available tasks:

- English → French
- English → Hindi
- English → Kannada
- English → Telugu
- English → Tamil
- Text Generation

The application processes the selected task and displays the generated or
translated output on the same web page.

## ✨ Features

- Multilingual text translation
- English to French translation
- English to Hindi translation
- English to Kannada translation
- English to Telugu translation
- English to Tamil translation
- AI-based text generation
- Simple Flask web interface
- Dropdown-based task selection
- Displays results directly on the webpage

## 🧠 Models & Technologies

### Translation

The project uses Hugging Face Transformers translation pipelines for:

- English → French
- English → Hindi

📸 Screenshots

<img width="945" height="464" alt="Picture1" src="https://github.com/user-attachments/assets/1f8108df-cfe0-4ab5-8e05-20a1fb775e2c" />


Models used:

```text
Helsinki-NLP/opus-mt-en-fr
Helsinki-NLP/opus-mt-en-hi
```
🚀 How to Run

1. Clone the repository
```
git clone https://github.com/yourusername/multilingual-llm-flask-project.git
```
2. Open the project directory
```
cd Multilingual_LLM_Flask_Project1
```
3. Create a virtual environment
```
python -m venv venv
```
4. Activate the virtual environment

Windows
```
venv\Scripts\activate
```
Linux / macOS
```
source venv/bin/activate
```
5. Install dependencies
```
pip install -r requirements.txt
```
6. Run the Flask application
```
python app.py
```
7. Open the application

Open your browser and go to:
```
http://127.0.0.1:5000/
```

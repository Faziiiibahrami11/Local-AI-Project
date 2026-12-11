# Local AI Assistant 🤖

A simple local AI assistant developed using Python and Ollama, powered by the Qwen2.5 1.5B language model.

## 📌 Project Overview

This project is an interactive AI assistant that runs locally on a computer. It uses the Ollama platform to communicate with the Qwen2.5 model and generate responses to user questions.

The main goal of this project is to build and run a lightweight local AI assistant using Python.

## 🧠 AI Model

- **Model:** Qwen2.5
- **Parameters:** 1.5 Billion (1.5B)
- **Quantization:** Q4_K_M
- **Context Length:** 512 tokens (configured in the Python application)

## 🛠 Technologies Used

- Python
- Ollama
- Qwen2.5 1.5B

## ✨ Features

- Runs AI locally without using a cloud-based AI API
- Answers user questions
- Supports English and Persian input
- Interactive command-line interface
- Configurable context length and generation settings
- Safety Filter for detecting predefined abusive and unauthorized requests
- Prompt-based safety rules for respectful and responsible AI responses
## 📂 Project Structure

```text
Local_AI_Project/
│
├── local_ai.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Install Ollama

Download and install Ollama from:

https://ollama.com/

### 2. Download the AI Model

Run the following command:

```bash
ollama pull qwen2.5:1.5b
```

### 3. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python local_ai.py
```

## 🧪 Testing

The application was tested with English and Persian questions to evaluate its response generation and local execution.

## 👩‍💻 Author

Developed as part of an AI and Python internship project.
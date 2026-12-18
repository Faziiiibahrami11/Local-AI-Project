# Local AI & Machine Learning Assistant 🤖

A Python-based local AI assistant powered by **Ollama**, **OpenClaw**, and **Qwen2.5**. This project explores local Large Language Models (LLMs), Python programming assistance, dataset preparation, and machine learning workflows.

## 📌 Project Overview

Local AI Assistant is an interactive application designed to run AI models locally on a personal computer.

The project uses Ollama to run Qwen2.5 models and Python to build the assistant's functionality. OpenClaw is also configured as an additional AI agent interface connected to the local Ollama model.

It also includes a preliminary programming dataset for future model fine-tuning experiments.

## 🧠 AI Models

The following models are available in the local Ollama environment:

| Model | Parameters | Quantization |
|---|---:|---|
| Qwen2.5 1.5B | 1.5 Billion | Q4_K_M |
| Qwen2.5 0.5B | 494 Million | Q4_K_M |

## 🛠 Technologies

- Python
- Ollama
- OpenClaw
- Qwen2.5
- PyTorch
- Hugging Face Transformers
- PEFT
- Git and GitHub

## ✨ Project Features

- Local AI model execution
- Interactive Python-based assistant
- English and Persian input support
- Programming-related question answering
- Conversation memory functionality
- Dataset analysis
- CSV data analysis
- Programming dataset preparation
- OpenClaw agent interface connected to Ollama

## 🔗 OpenClaw Integration

OpenClaw was configured as an AI agent interface and connected to the local Ollama service.

- **AI Runtime:** OpenClaw
- **Model Provider:** Ollama
- **Default Model:** Qwen2.5 1.5B
- **Connection:** Local Ollama endpoint

This setup allows interaction with the local Qwen model through the OpenClaw dashboard.

## 📂 Project Structure

```text
Local_AI_Project/
│
├── agent.py
├── local_ai.py
├── memory.py
├── dataset_analyzer.py
├── test_training_data.py
├── students.csv
├── requirements.txt
├── README.md
│
└── training_data/
    ├── python_basics.txt
    ├── machine_learning.txt
    └── python_qa.jsonl
```

## ⚙️ Installation

### 1. Install Ollama

https://ollama.com/

### 2. Download Qwen2.5

```bash
ollama pull qwen2.5:1.5b
```

### 3. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Python Application

```bash
python local_ai.py
```

## 📚 Dataset Preparation

The project includes educational programming data covering:

- Python fundamentals
- Variables and data types
- Functions and loops
- Machine Learning fundamentals
- Programming questions and answers
- Basic code error detection

The `python_qa.jsonl` file contains instruction-based examples prepared for future supervised fine-tuning experiments.

## 🚧 Development Status

**Current Status: In Development**

Completed:
- Local Ollama setup
- Qwen2.5 model integration
- OpenClaw configuration and connection
- Python project structure
- Initial programming datasets
- Dataset format validation
- GitHub repository setup

Planned:
- LoRA fine-tuning
- Model evaluation
- Fine-tuned model integration with Ollama
- Further dataset expansion

**Note:** The current Qwen2.5 models have not yet undergone fine-tuning using this project's dataset.

## 👩‍💻 Author

Developed as part of an AI and Machine Learning internship project.

**GitHub:** [Faziiiibahrami11](https://github.com/Faziiiibahrami11)
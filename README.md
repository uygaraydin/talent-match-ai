# 🎯 TalentMatch AI

An AI-powered CV evaluation system that analyzes candidate suitability for job positions using advanced language models and provides comprehensive HR assessments.

## Features

* AI-powered CV analysis using OpenAI GPT-4
* Smart job-candidate compatibility analysis with LinkedIn integration
* PDF text extraction and processing
* Comprehensive evaluation with 0-10 scoring system
* Detailed feedback on strengths and weaknesses
* Clean and professional Streamlit interface
* Turkish language support for evaluations

## 🎬 Demo

![Demo Video](./demo.gif)

## Installation

**Option 1: Using pipenv (recommended)**

```bash
git clone https://github.com/uygaraydin/talent-match-ai.git
cd talent-match-ai
pipenv install
```

**Option 2: Using pip**

```bash
git clone https://github.com/uygaraydin/talent-match-ai.git
cd talent-match-ai
pip install -r requirements.txt
```

## Environment Setup

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key
SCRAPIN_API_KEY=your_scrapin_api_key
LANGCHAIN_API_KEY=your_langchain_api_key
```

### Get your API keys:
* **OpenAI API**: https://platform.openai.com/
* **Scrapin.io API**: https://scrapin.io/ (for LinkedIn job scraping)
* **LangChain API**: https://smith.langchain.com/ (optional, for tracing)

## Usage

**If using pipenv:**

```bash
pipenv shell
streamlit run app.py
```

**If using pip:**

```bash
streamlit run app.py
```

Then open your browser and go to `http://localhost:8501`

### How to use:
1. **Upload a PDF CV** using the file uploader
2. **Enter a LinkedIn job URL** in the text input
3. **Click "Analiz Yap"** to get comprehensive evaluation

## How It Works

The system follows this workflow:
1. Extracts text content from uploaded PDF CV
2. Scrapes job details from LinkedIn posting URL
3. Uses GPT-4 to evaluate candidate-job compatibility
4. Provides detailed evaluation with scoring and recommendations

## Project Structure

```
├── app.py                # Streamlit web interface
├── chain/
│   └── chain.py         # AI evaluation logic with LangChain
├── func/
│   ├── cv_loader.py     # PDF text extraction utilities
│   └── linkedin_scrap.py # LinkedIn job scraping functions
├── models/
│   └── output_parser.py # Pydantic data models for structured output
├── Pipfile              # Pipenv dependencies
├── requirements.txt     # Pip dependencies
├── .env                 # Environment variables (you create this)
├── .gitignore          # Git ignore file
└── README.md           # This file
```

## Dependencies

```txt
streamlit==1.48.1
langchain-openai==0.3.30
langchain-core==0.3.74
langchain-community==0.3.27
python-dotenv==1.1.1
requests==2.32.4
pdfplumber==0.11.7
```

## Contributing

Feel free to submit issues and pull requests to improve the application!



# Finance Chatbot 

![Finance Chatbot Interface](images/web_interface.png)

## Table of Contents
- [Overview](#overview)
- [Business Problem](#business-problem)
- [Features](#features)
- [System Design](#system-design)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Setup & Installation](#setup--installation)
- [Environment Variables](#environment-variables)
- [Scripts](#scripts)
- [Component Overview](#component-overview)
- [GCP CI/CD Deployment](#gcp-cicd-deployment-with-github-actions)
- [API Integration](#api-integration)
- [Development Guidelines](#development-guidelines)
- [Troubleshooting](#troubleshooting)
- [License](#license)

## Overview

This project is a powerful AI-driven finance chatbot that empowers business analysts to seamlessly interact with confidential financial documents through a conversational interface. It integrates modern technologies like Google Gemini (Generative AI), LangChain, Pinecone vector database, and Flask to build a smart, scalable document analysis system.

## Business Problem

As part of supporting the Business Analysis team, this solution helps them access insights from confidential documents—especially PDF files—in a way that's fast, secure, and user-friendly. The goal is to enable strategic decisions that drive business transformation by allowing natural-language interactions with sensitive financial content.

Key challenges addressed:
- **Quick Access**: Eliminate delays in document analysis
- **Natural Language**: Conversational interface for complex queries  
- **Security**: Respectful handling of confidential financial data
- **User Experience**: Intuitive, responsive interface for analysts
- **Scalability**: Handle large volumes of financial documents

## Features

- 📄 **Document Upload & Processing**: Support for PDF and text documents
- 🔍 **AI-Powered Search**: Semantic search using vector embeddings
- 💬 **Conversational Interface**: Natural language queries and responses
- 🔐 **Secure Document Handling**: Confidential document processing
- ⚡ **Fast Retrieval**: Optimized with Pinecone vector database
- 🎯 **Context-Aware Responses**: RAG (Retrieval-Augmented Generation) implementation
- 📊 **Business Intelligence**: Extract insights from financial documents
- 🌐 **Web Interface**: User-friendly Flask-based frontend
- ☁️ **Cloud Deployment**: GCP integration with CI/CD pipeline

## System Design

![System Architecture](images/system_design.png)

The system follows a modern microservices architecture:

1. **Document Ingestion**: Upload and preprocessing of financial documents
2. **Text Extraction**: Convert PDFs to searchable text
3. **Embedding Generation**: Create vector representations using Gemini
4. **Vector Storage**: Store embeddings in Pinecone for fast retrieval
5. **Query Processing**: Natural language query understanding
6. **Retrieval & Generation**: RAG-based response generation
7. **Web Interface**: Flask-based user interface

## Tech Stack

**Backend Framework**: Flask  
**AI/ML**: Google Gemini, LangChain  
**Vector Database**: Pinecone  
**Document Processing**: PyPDF2
**Frontend**: HTML, CSS
**Cloud Platform**: Google Cloud Platform (GCP)  
**Containerization**: Docker  
**CI/CD**: GitHub Actions  
**Version Control**: Git

## Project Structure

```
finance-chatbot/
│── README.md                 # Documentation
│── requirements.txt          # Python dependencies
│── .env                     # Environment variables
│── Dockerfile              # Container configuration
│── .gitignore              # Git ignore rules
│
├── .github/                # GitHub Actions workflows
│   └── workflows/
│       └── cicd.yaml      # CI/CD pipeline
│
├── app/                    # Main application package
│   ├── __init__.py
│   └── app.py             # Flask application entry point
│
├── src/                   # Source code
│   ├── __init__.py
│   ├── helper.py          # Utility functions
│   └── propmt.py          # AI prompt templates
│
├── data/                  # Document storage
│   └── (uploaded documents)
│
├── research/              # Research and experiments
│   └── trials.ipynb      # Jupyter notebooks
│
├── static/               # Static web assets
│   ├── css/
│
│
│
├── templates/            # HTML templates
│   └── chat.html        # Main chat interface
│
├── venv/                # Virtual environment
│
└── images/              # Documentation images
    ├── web_interface.png
    └── system_design.png
```

## Setup & Installation

### STEP 1: Clone the repository

```bash
git clone https://github.com/nadiralam/finance-chatbot.git
cd Finance_Chatbot
```

### STEP 2: Create a virtual environment

```bash
python -m venv finance_chatbot
```

**Activate virtual environment:**

Linux/Mac:
```bash
source finance_chatbot/bin/activate
```

Windows:
```bash
finance_chatbot\Scripts\activate
```

### STEP 3: Install dependencies

```bash
pip install -r requirements.txt
```

### STEP 4: Set up environment variables

Create a `.env` file in the root directory:

```bash
PINECONE_API_KEY=xxxxxxxxxxxxxxxxxxxxxxxxxxxxx
GEMINI_API_KEY=xxxxxxxxxxxxxxxxxxxxxxxxxxxxx
GOOGLE_API_KEY=xxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

### STEP 5: Initialize vector store

```bash
# Store embeddings to Pinecone
python store_index.py
```

### STEP 6: Run the application

```bash
python app.py
```

Open your browser and navigate to:
```bash
http://localhost:5000
```

## Environment Variables

Create a `.env` file with the following variables:

```env
# Pinecone Configuration
PINECONE_API_KEY=your_pinecone_api_key
PINECONE_ENVIRONMENT=your_pinecone_environment
PINECONE_INDEX_NAME=finance-chatbot-index

# Google Gemini Configuration  
GEMINI_API_KEY=your_gemini_api_key
GOOGLE_API_KEY=your_google_api_key

# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True

# GCP Configuration (for deployment)
GCP_PROJECT_ID=your_project_id
GCP_REGION=us-central1
```

## Scripts

**Development Scripts:**
```bash
# Run application
python app.py

# Initialize vector database
python store_index.py

# Run tests
pytest tests/

# Format code
black src/ app/

# Check code quality
flake8 src/ app/
```

## Component Overview

### Core Services

**Document Processing Service**: Handles PDF extraction and text preprocessing  
**Embedding Service**: Generates vector embeddings using Gemini  
**Vector Store Service**: Manages Pinecone operations  
**Chat Service**: Processes conversational queries  
**RAG Service**: Implements retrieval-augmented generation  

### API Endpoints

- `POST /upload` → Upload and process documents
- `POST /chat` → Submit queries and get responses  
- `GET /documents` → List processed documents
- `DELETE /documents/{id}` → Remove documents

### Pages Overview

- `/` → Main chat interface
- `/upload` → Document upload page
- `/admin` → Administrative dashboard

## GCP CI/CD Deployment with GitHub Actions

### 1. Enable required GCP services

```bash
gcloud services enable artifactregistry.googleapis.com run.googleapis.com
```

### 2. Create Artifact Registry for Docker images

```bash
gcloud artifacts repositories create finance-chatbot-repo \
  --repository-format=docker \
  --location=us-central1 \
  --description="Docker repo for Finance Chatbot CI/CD"
```

### 3. Service Account and Permissions

**Create service account:**
```bash
gcloud iam service-accounts create github-cicd \
  --description="Service Account for GitHub Actions CI/CD" \
  --display-name="github-cicd"
```

**Grant IAM roles:**
```bash
SA_EMAIL=finance-chatbot@your-project-id.iam.gserviceaccount.com

# Artifact Registry push permission
gcloud projects add-iam-policy-binding your-project-id \
  --member="serviceAccount:$SA_EMAIL" \
  --role="roles/artifactregistry.writer"

# Cloud Run deploy permission  
gcloud projects add-iam-policy-binding your-project-id \
  --member="serviceAccount:$SA_EMAIL" \
  --role="roles/run.admin"

# Service Account User role
gcloud projects add-iam-policy-binding your-project-id \
  --member="serviceAccount:$SA_EMAIL" \
  --role="roles/iam.serviceAccountUser"
```

### 4. GitHub Secrets Configuration

Add these secrets to your GitHub repository:

- `GCP_SA_KEY`: Service account JSON key
- `GCP_PROJECT_ID`: Your GCP project ID
- `PINECONE_API_KEY`: Pinecone API key
- `GEMINI_API_KEY`: Google Gemini API key

### 5. Docker Configuration

The project includes a `Dockerfile` for containerization:

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8080

CMD ["python", "app.py"]
```

### 6. GitHub Actions Workflow

The `.github/workflows/cicd.yaml` file handles:
- Code testing and validation
- Docker image building
- GCP Artifact Registry push
- Cloud Run deployment

## API Integration

**Pinecone Vector Database**: Stores and retrieves document embeddings  
**Google Gemini API**: Generates embeddings and responses  
**LangChain**: Orchestrates LLM interactions and RAG pipeline  
**Flask**: Provides RESTful API endpoints

## Development Guidelines

- Follow **PEP8** coding standards
- Write **unit tests** for new features  
- Keep **secrets in .env** files
- Use **type hints** for better code clarity
- **Document functions** with docstrings
- **Commit frequently** with descriptive messages
- **Test locally** before pushing to repository

## Troubleshooting

**Common Issues:**

1. **API Key Errors**
   - Ensure `.env` file exists and contains valid API keys
   - Check API key permissions and quotas

2. **Pinecone Connection Issues**
   - Verify Pinecone API key and environment
   - Check index name configuration

3. **Document Processing Errors**
   - Ensure uploaded files are valid PDFs
   - Check file size limitations

4. **Dependency Issues**
   - Use fresh virtual environment
   - Update pip: `pip install --upgrade pip`
   - Clear pip cache: `pip cache purge`

5. **Flask Application Issues**
   - Check port availability (default: 5000)
   - Verify Flask environment variables

**Debug Commands:**
```bash
# Check Python version
python --version

# List installed packages  
pip list

# Test API endpoints
curl -X POST http://localhost:5000/chat -d '{"query": "test"}'
```

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

**Built by  Nadir**
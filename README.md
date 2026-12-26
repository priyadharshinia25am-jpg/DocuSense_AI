# DocuSense AI 📄🤖
### AI-Powered Document Intelligence and Verification System

DocuSense AI is an AI-powered document intelligence platform that helps users understand, analyze, and extract meaningful information from PDF documents.

Instead of manually searching through lengthy documents, users can upload a PDF and ask questions about its contents. The system extracts document text and uses Google's Gemini AI to generate relevant answers.

## 🚀 Project Overview

Documents often contain large amounts of information, making it difficult to find specific details quickly.

DocuSense AI aims to simplify this process by combining PDF text extraction, artificial intelligence, and natural language question answering.

## ✨ Key Features

- **PDF Upload:** Upload PDF documents for analysis.
- **Text Extraction:** Extract text from PDF pages using PyMuPDF.
- **AI-Powered Question Answering:** Ask questions about uploaded documents using Gemini AI.
- **Page-Based Evidence:** Extracted content retains page information to support document-based answers.
- **Document Understanding:** Retrieve relevant information without manually reading the entire document.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API development |
| React | Frontend development |
| Tailwind CSS | UI styling |
| Google Gemini API | AI-powered question answering |
| PyMuPDF | PDF text extraction |
| JavaScript | Frontend functionality |
| Uvicorn | Backend server |

## 📂 Project Structure

```text
DocuSense-AI/
│
├── backend/
│   ├── main.py
│   ├── document_processor.py
│   ├── rag_pipeline.py
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

```bash
cd DocuSense-AI
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

```powershell
venv\Scripts\activate
```

### 3. Install Backend Dependencies

```bash
pip install -r backend/requirements.txt
```

### 4. Configure Gemini API

Create a `.env` file inside the `backend` folder.

Add:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your actual Gemini API key.

**Important:** Never upload your API key or `.env` file to GitHub.

### 5. Start the Backend

Run this command from the project root:

```bash
python -m uvicorn backend.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 6. Start the Frontend

Open another terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Open the frontend URL displayed in your terminal.

## 🔄 How It Works

1. The user uploads a PDF document.
2. FastAPI receives the uploaded document.
3. PyMuPDF extracts text from the PDF pages.
4. The extracted document text is made available for question answering.
5. The user submits a question.
6. The backend sends the document content and question to Gemini AI.
7. Gemini generates an answer based on the supplied document content.
8. The answer is returned to the application.

## 🔗 Backend API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend welcome endpoint |
| GET | `/health` | Check backend health |
| POST | `/upload` | Upload and extract PDF text |
| POST | `/ask` | Ask questions about document content |

## 🔮 Future Enhancements

- Retrieval-Augmented Generation (RAG) for retrieving relevant document sections.
- Evidence verification with precise page citations.
- Automatic detection of missing information.
- Document comparison and conflict detection.
- Multi-document question answering.
- Automatic document summarization.
- Action-item and requirement extraction.
- OCR support for scanned PDF documents.
- Improved source-grounded answers.

## ⚠️ Current Limitations

- The current document-processing workflow focuses on PDF files.
- Text extraction may not work correctly with scanned PDFs.
- Answer accuracy depends on the quality of extracted text and AI responses.
- Advanced verification and multi-document analysis are planned enhancements, not yet completed features.

## 🎯 Project Objective

The objective of DocuSense AI is to make document analysis faster, easier, and more accessible through artificial intelligence.

The project explores how AI can reduce manual document-reading effort and help users retrieve information from complex documents.

---

**Developed as an AI-powered document intelligence project.**

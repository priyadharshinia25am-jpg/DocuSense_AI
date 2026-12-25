from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from backend.document_processor import extract_text_from_pdf
from backend.rag_pipeline import ask_gemini

app = FastAPI(title="DocuSense AI")

uploaded_document_pages = []

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {"message": "Welcome to DocuSense AI"}


@app.get("/health")
def health():
    return {"status": "Backend is running"}


@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    global uploaded_document_pages

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    content = await file.read()

    try:
        extracted_pages = extract_text_from_pdf(content)

        if not extracted_pages:
            raise HTTPException(
                status_code=400,
                detail="No text could be extracted from this PDF."
            )

        for page in extracted_pages:
            page["filename"] = file.filename

        uploaded_document_pages.extend(extracted_pages)

        return {
            "filename": file.filename,
            "total_pages": len(extracted_pages),
            "total_uploaded_pages": len(uploaded_document_pages),
            "message": "PDF uploaded successfully"
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

@app.post("/ask")
def ask_document(request: QuestionRequest):

    if not uploaded_document_pages:
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF first."
        )

    try:
        result = ask_gemini(
            uploaded_document_pages,
            request.question
        )

        return {
            "question": request.question,
            "answer": result["answer"],
            "sources": result["sources"]
        }

    except Exception as e:
        print("Gemini Error:", str(e))

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
from fastapi import FastAPI, UploadFile, HTTPException
from pypdf import PdfReader
from pypdf.errors import PdfReadError
app=FastAPI(title="Doc Check")
@app.get("/health")
def health_check():
    return {"message": "App is Healthy so is Doccheck"}
def read_pages(file: UploadFile):
    try:
        reader=PdfReader(file.file)
    except PdfReadError:
        raise HTTPException(status_code=400,detail="Please upload a PDF file")
    pages=[]
    for number,page in enumerate(reader.pages,start=1):
        text=page.extract_text()
        pages.append({"page": number, "text": text, "length": len(text)})
    return pages                   


@app.post("/upload")
def upload_document(file:UploadFile):
    pages=read_pages(file)          
    return {"filename": file.filename, "total_pages": len(pages), "pages": pages}
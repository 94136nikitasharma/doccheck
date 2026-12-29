from fastapi import FastAPI, UploadFile
from pypdf import PdfReader
app=FastAPI(title="Doc Check")
@app.get("/health")
def health_check():
    return {"message": "App is Healthy so is Doccheck"}

@app.post("/upload")
def upload_document(file:UploadFile):
    reader=PdfReader(file.file)
    total=len(reader.pages)
    pages=[]
    for number,page in enumerate(reader.pages,start=1):
        text=page.extract_text()
        pages.append({"page": number, "text": text, "length": len(text)})

   

    return {"filename": file.filename, "total_pages" :total, "pages" :pages}

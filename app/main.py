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

@app.post("/check")
def check_document(file: UploadFile):
    pages=read_pages(file)
    problems=[]
    has_signature = False         
    for card in pages:
        if "version" not in card["text"].lower():
            problems.append({"page" : card["page"],"problem" : "Version is missing"})
        if card["length"] < 50:
            problems.append({"page": card["page"], "problem": "Page looks blank"})

        if "signature" in card["text"].lower():
            has_signature = True              
    if not has_signature:                             
        problems.append({"page": None, "problem": "No Signature Found"})
    
    return {"filename": file.filename, "problems": problems}


from fastapi import FastAPI
app=FastAPI(title="Doc Check")
@app.get("/health")
def health_check():
    return {"message": "App is Healthy so is Doccheck"}

from fastapi import FastAPI, Depends, Response
from sqlalchemy.orm import Session
from Session_12.btth.database import engine, Base, get_db
from schema import DocumentCreate
import Session_12.btth.use_service as use_service

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/documents")
def get_all_documents(response: Response, db: Session = Depends(get_db)):
    list_documents = use_service.get_all_documents_service(db)
    response.status_code = 200
    return list_documents

@app.post("/documents")
def create_document(response: Response, request: DocumentCreate, db: Session = Depends(get_db)):
    new_document = use_service.create_document_service(db, request)
    response.status_code = 201
    return new_document

@app.delete("/documents/{document_id}")
def delete_document(response: Response, document_id: int, db: Session = Depends(get_db)):
    is_deleted = use_service.delete_document_service(db, document_id)
    
    if is_deleted == False:
        response.status_code = 404
        return {"message": "Document not found"}
        
    response.status_code = 200
    return {"message": "Document deleted successfully"}
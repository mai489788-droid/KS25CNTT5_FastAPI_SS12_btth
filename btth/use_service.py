from sqlalchemy.orm import Session
from Session_12.btth.models import DocumentModel
from schema import DocumentCreate

def get_all_documents_service(db: Session):
    return db.query(DocumentModel).all()

def create_document_service(db: Session, request: DocumentCreate):
    new_document = DocumentModel(
        title=request.title,
        subject=request.subject,
        document_type=request.document_type,
        file_url=request.file_url
    )
    
    db.add(new_document)
    db.commit()
    db.refresh(new_document)
    return new_document

def delete_document_service(db: Session, document_id: int):
    document_to_delete = db.query(DocumentModel).filter(DocumentModel.id == document_id).first()
    
    if document_to_delete != None:
        db.delete(document_to_delete)
        db.commit()
        return True
        
    return False
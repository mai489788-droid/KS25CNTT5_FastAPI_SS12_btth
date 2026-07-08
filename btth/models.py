from sqlalchemy import Column, Integer, String
from Session_12.btth.database import Base

class DocumentModel(Base):
    __tablename__ = "documents"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(255), nullable=False)
    subject = Column(String(255), nullable=False)
    document_type = Column(String(50), nullable=False)
    file_url = Column(String(255), nullable=False)  
from pydantic import BaseModel

class DocumentMetadata(BaseModel):
    source: str
    file_type: str
    chunk_index: int = 0
    start_index: int = 0
    end_index: int | None = None

class Document(BaseModel):
    content: str
    metadata: DocumentMetadata
from pathlib import Path

from ai_knowledge_assistant.schemas.document import Document, DocumentMetadata


def load_document(file_path: str) -> Document:
    path = Path(file_path)

    content = path.read_text(encoding="utf-8")

    return Document(
        content=content,
        metadata=DocumentMetadata(source=file_path, file_type="md", chunk_index=0, start_index=0, end_index=len(content)),
    )
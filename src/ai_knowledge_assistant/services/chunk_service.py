from ai_knowledge_assistant.schemas.document import Document


def split_text(
    doc: Document,
    chunk_size: int = 1000,
    chunk_overlap: int = 200,
) -> list[Document]:
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    if not 0 <= chunk_overlap < chunk_size:
        raise ValueError("chunk_overlap must satisfy 0 <= chunk_overlap < chunk_size")

    text = doc.content
    step = chunk_size - chunk_overlap
    chunks: list[Document] = []
    start = 0

    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunks.append(
            Document(
                content=text[start:end],
                metadata=doc.metadata.model_copy(
                    update={
                        "chunk_index": len(chunks),
                        "start_index": start,
                        "end_index": end,
                    }
                ),
            )
        )
        if end == len(text):
            break
        start += step

    return chunks
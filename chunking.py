
def fixed_size_chunking(
    text: str,
    chunk_size: int = 500,
    overlap: int = 100
) -> list[str]:
    """Split text into fixed-size chunks with overlap."""

    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]

        if chunk.strip():
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def recursive_chunking(
    text: str,
    chunk_size: int = 500,
    overlap: int = 100
) -> list[str]:
    """Split text using paragraph, sentence, and word boundaries."""

    separators = ["\n\n", "\n", ". ", " "]

    def split_text(text: str, separators: list[str]) -> list[str]:
        if len(text) <= chunk_size:
            return [text]

        if not separators:
            return [
                text[i:i + chunk_size]
                for i in range(0, len(text), chunk_size)
            ]

        separator = separators[0]
        parts = text.split(separator)

        if len(parts) == 1:
            return split_text(text, separators[1:])

        result = []

        for part in parts:
            if len(part) <= chunk_size:
                result.append(part)
            else:
                result.extend(
                    split_text(part, separators[1:])
                )

        return result

    pieces = split_text(text, separators)

    chunks = []
    current_chunk = ""

    for piece in pieces:
        if not piece.strip():
            continue

        if len(current_chunk) + len(piece) + 1 <= chunk_size:
            if current_chunk:
                current_chunk += " " + piece
            else:
                current_chunk = piece
        else:
            if current_chunk:
                chunks.append(current_chunk)

            current_chunk = piece

    if current_chunk:
        chunks.append(current_chunk)

    # Add overlap between consecutive chunks
    if overlap > 0 and len(chunks) > 1:
        overlapped_chunks = [chunks[0]]

        for i in range(1, len(chunks)):
            previous_chunk = chunks[i - 1]
            current = chunks[i]

            overlap_text = previous_chunk[-overlap:]

            overlapped_chunks.append(
                overlap_text + " " + current
            )

        chunks = overlapped_chunks

    return chunks


def chunk_text(
    text: str,
    strategy: str,
    chunk_size: int = 500,
    overlap: int = 100
) -> list[str]:
    """Choose a chunking strategy."""

    if strategy == "fixed":
        return fixed_size_chunking(
            text,
            chunk_size,
            overlap
        )

    elif strategy == "recursive":
        return recursive_chunking(
            text,
            chunk_size,
            overlap
        )

    else:
        raise ValueError(
            "Strategy must be 'fixed' or 'recursive'"
        )

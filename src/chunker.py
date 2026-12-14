from pydantic import BaseModel
import re
from typing import List


def find_heading_starts(text: str) -> List[int]:
    """Return the character index where each Markdown heading begins."""
    return [
        m.start()
        for m in re.finditer(r"^#+ .*", text, re.MULTILINE)
    ]


class Chunk(BaseModel):
    """A piece of a file, with its position in the original text."""
    file_path: str
    first_character_index: int
    last_character_index: int
    text: str


def split_by_headings(text: str) -> List[tuple[int, int]]:
    """Split text into (start, end) spans, one per heading section."""
    start = find_heading_starts(text)
    boundaries = [0] + start + [len(text)]

    return [
        (a, b)
        for a, b in zip(boundaries, boundaries[1:])
        if a < b
    ]


def split_long_span(
        start: int, end: int, max_size: int
) -> List[tuple[int, int]]:
    """Cut the span [stsrt, end] intro pieces of at mot max_size."""
    spans: List[tuple[int, int]] = []
    for s in range(start, end, max_size):
        spans.append((s, min(s + max_size, end)))
    return spans


def chunk_markdown(
    file_path: str, text: str, max_size: int = 2000
) -> List[Chunk]:
    """Split a Markdown file into chunks of at most max_size chars."""
    chunks: List[Chunk] = []
    for (a, b) in split_by_headings(text):
        for (s, e) in split_long_span(a, b, max_size):
            piece = text[s:e]
            if not piece.strip():
                continue
            chunks.append(
                Chunk(
                    file_path=file_path,
                    first_character_index=s,
                    last_character_index=e,
                    text=piece
                )
            )
    return chunks

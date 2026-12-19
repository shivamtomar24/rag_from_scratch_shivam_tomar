"""Plain Markdown/PDF ingestion and two deterministic character-based chunkers."""
from pathlib import Path
import re
from pypdf import PdfReader
from src.models import Document, Chunk

META = re.compile(r"^([a-z_]+):\s*(.*?)\s*$")
HEADING = re.compile(r"(?m)^#{1,6}\s+.+$")

def load_documents(folder: str | Path) -> list[Document]:
    folder = Path(folder)
    if not folder.is_dir():
        raise FileNotFoundError(f"Source directory not found: {folder}")
    documents: list[Document] = []
    for path in sorted(folder.iterdir()):
        if path.suffix.lower() not in {".md", ".pdf"}:
            continue
        if path.suffix.lower() == ".pdf":
            reader = PdfReader(str(path))
            raw = "\n\n".join(page.extract_text() or "" for page in reader.pages)
        else:
            raw = path.read_text(encoding="utf-8")
        # Both Markdown and text-based PDFs use simple key: value metadata lines.
        lines = raw.splitlines()
        metadata: dict[str, str] = {}
        body_start = 0
        for i, line in enumerate(lines):
            if not line.strip() and not metadata:
                continue
            match = META.fullmatch(line.strip())
            if match and match.group(1) in {"doc_id", "category", "effective_date", "title"}:
                metadata[match.group(1)] = match.group(2)
                body_start = i + 1
            else:
                break
        required = {"doc_id", "category", "effective_date"}
        if not required.issubset(metadata):
            raise ValueError(f"Missing {required - metadata.keys()} metadata in {path}")
        body = "\n".join(lines[body_start:]).strip()
        if not body:
            raise ValueError(f"Empty document: {path}")
        documents.append(Document(doc_id=metadata["doc_id"], category=metadata["category"],
                                  effective_date=metadata["effective_date"],
                                  title=metadata.get("title", path.stem), source=str(path), text=body))
    ids = [d.doc_id for d in documents]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate doc_id detected")
    return documents

def _windows(text: str, size: int, overlap: int) -> list[str]:
    if size < 1 or overlap < 0 or overlap >= size:
        raise ValueError("Require size >= 1 and 0 <= overlap < size")
    result: list[str] = []
    start = 0
    while start < len(text):
        segment = text[start:start + size].strip()
        if segment:
            result.append(segment)
        if start + size >= len(text):
            break
        start += size - overlap
    return result

def _sections(text: str) -> list[str]:
    """Keep each heading with its following paragraphs."""
    matches = list(HEADING.finditer(text))
    if not matches:
        return [text]
    sections = []
    if text[:matches[0].start()].strip():
        sections.append(text[:matches[0].start()].strip())
    for i, m in enumerate(matches):
        end = matches[i+1].start() if i+1 < len(matches) else len(text)
        sections.append(text[m.start():end].strip())
    return sections

def chunk_documents(documents: list[Document], strategy: str = "section",
                    size: int = 900, overlap: int = 120) -> list[Chunk]:
    if strategy not in {"fixed", "section"}:
        raise ValueError("strategy must be fixed or section")
    if size < 1 or not 0 <= overlap < size:
        raise ValueError("Invalid chunk size/overlap")
    chunks: list[Chunk] = []
    for doc in documents:
        if strategy == "fixed":
            parts = _windows(doc.text, size, overlap)
        else:
            parts = []
            for section in _sections(doc.text):
                # Section-aware: preserve paragraphs when possible, split oversized
                # paragraphs by overlapping character windows.
                paragraphs = re.split(r"\n\s*\n", section)
                current = ""
                for paragraph in paragraphs:
                    paragraph = paragraph.strip()
                    if not paragraph:
                        continue
                    if len(paragraph) > size:
                        if current:
                            parts.append(current)
                            current = ""
                        parts.extend(_windows(paragraph, size, overlap))
                    elif current and len(current) + 2 + len(paragraph) > size:
                        parts.append(current)
                        current = paragraph
                    else:
                        current = f"{current}\n\n{paragraph}" if current else paragraph
                if current:
                    parts.append(current)
        for index, part in enumerate(parts):
            chunks.append(Chunk(doc_id=doc.doc_id, chunk_id=f"{doc.doc_id}::c{index:03d}",
                                category=doc.category, effective_date=doc.effective_date,
                                source=doc.source, text=part))
    return chunks

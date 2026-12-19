from pydantic import BaseModel, ConfigDict, Field

class Document(BaseModel):
    doc_id: str
    category: str
    effective_date: str
    title: str
    source: str
    text: str

class Chunk(BaseModel):
    doc_id: str
    chunk_id: str
    category: str
    effective_date: str
    source: str
    text: str

class Citation(BaseModel):
    model_config = ConfigDict(extra="forbid")
    doc_id: str
    chunk_id: str
    quote: str

class Answer(BaseModel):
    model_config = ConfigDict(extra="forbid")
    answer: str
    citations: list[Citation] = Field(default_factory=list)
    grounded: bool

class Hit(BaseModel):
    chunk: Chunk
    score: float

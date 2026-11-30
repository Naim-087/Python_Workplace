
from pydantic import (
    BaseModel,
    Field,
    field_validator,
    model_validator
)


class AIResponse(BaseModel):

    question: str = Field(min_length=3)
    answer: str = Field(min_length=1)
    confidence: float = Field(ge=0, le=1)
    sources: list[str] = []

    # Validate individual field
    @field_validator("answer")
    @classmethod
    def clean_answer(cls, value):

        value = value.strip()

        if not value:
            raise ValueError("Answer cannot be empty")

        return value

    # Validate relationships between fields
    @model_validator(mode="after")
    def check_sources(self):

        if self.confidence >= 0.8 and not self.sources:
            raise ValueError(
                "High-confidence answers must include sources"
            )

        return self


# Simulated LLM output
llm_response = {
    "question": "What is RAG?",
    "answer": " RAG combines retrieval with generation. ",
    "confidence": "0.95",
    "sources": ["rag_document.pdf"]
}


response = AIResponse(**llm_response)

print(response)

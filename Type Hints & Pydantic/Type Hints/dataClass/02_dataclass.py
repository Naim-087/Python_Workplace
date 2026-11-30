from dataclasses import dataclass

@dataclass
class AImodel:
    name: str
    provider: str
    temperature: float = 0.7
    max_tokens: int = 1000

model = AImodel(
    name="Clauda ai",
    provider="Anthropic"
)

print(model.max_tokens)
print(model.name)

from dataclasses import dataclass

@dataclass
class User:
    user_id : int
    name : str

@dataclass
class ModelConfig:
    model_name: str
    temperature : float

@dataclass
class AiRequest:
    user : User
    config: ModelConfig
    prompt: str

request = AiRequest(
    user=User(1, "Rahim"),
    config=ModelConfig("gpt-model", 0.7),
    prompt="Explain machine learning"
)

print(request.user.name)
print(request.config.model_name)
print(request.prompt)
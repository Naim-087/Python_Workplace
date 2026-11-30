#  Type coercion means automatically converting a value from one data type to another data type.

#  mode="before": Receives the raw input before Pydantic converts it to the declared type.
#  mode="after": Receives the value after Pydantic has converted and validated its type.


from pydantic import BaseModel, Field, field_validator
from typing import List


class CropRecommendation(BaseModel):

    crop: str
    confidence: float = Field(ge=0, le=1)
    suitable: bool
    recommended_crops: List[str]
    reason: str

    

   

    

    # BEFORE: clean raw LLM output
    @field_validator("crop", mode="before")
    @classmethod
    def clean_crop(cls, value):

        if isinstance(value, str):
            return value.strip().title()

        return value

    # AFTER: validate converted confidence
    @field_validator("confidence", mode="after")
    @classmethod
    def check_confidence(cls, value):

        if value < 0.5:
            raise ValueError(
                "Confidence is too low for this recommendation"
            )

        return value


# Simulated LLM response
llm_response = {
    "crop": " rice ",
    "confidence": "0.95",
    "suitable": "true",
    "recommended_crops": ["Rice", "Maize"],
    "reason": "Suitable soil and weather conditions"
}


# Validate LLM output
result = CropRecommendation(**llm_response)

print(result)
print(result.confidence)
print(result.suitable)
print(type(result.confidence))
print(type(result.suitable))

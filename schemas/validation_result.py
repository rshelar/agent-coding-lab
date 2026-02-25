from pydantic import BaseModel, Field

class ValidationResult(BaseModel):
    passed: bool = Field(description="True if the script passes all validation rules, False otherwise.")
    feedback: str = Field(description="Explanation of what passed or failed and why.")




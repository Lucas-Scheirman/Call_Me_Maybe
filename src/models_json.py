from pydantic import BaseModel, Field


class PromptTest(BaseModel):
    prompt: str


class ParameterType(BaseModel):
    type: str = Field(alias="type")


class FunctionDefinition(BaseModel):
    name: str
    description: str
    parameters: dict[str, ParameterType]
    returns: ParameterType

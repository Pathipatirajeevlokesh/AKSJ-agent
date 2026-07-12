from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    status: str = Field(examples=["ok"])


class VersionResponse(BaseModel):
    version: str
    environment: str

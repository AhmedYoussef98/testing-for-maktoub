from pydantic import BaseModel, Field
from typing import List, Optional




class LetterGenerationRequest(BaseModel):
    category: str = Field(..., description="The category of the letter")
    recpient_name: str = Field(..., description="The name of the recipient")
    recpient_job_title: str = Field(..., description="The title of the recipient")
    user_prompt: str = Field(..., description="The user's prompt or request for the letter")
    subject_matter: str = Field(..., description="The subject matter of the letter")
    is_first_communication: bool = Field(..., description="Indicates if this is the first communication with the recipient")
    organization_name: str = Field(..., description="The name of the organization sending the letter")


class LetterGenerationResponse(BaseModel):
    date: str = Field(..., description="The date of the letter")
    data_hajri: str = Field(..., description="The Hijri date of the letter")
    letter_id: str = Field(..., description="The unique identifier for the letter")
    basamllah: str = Field(..., description="The basamllah text")
    title: str = Field(..., description="The title of the letter")
    greeting_supplication: str = Field(..., description="The greeting and supplication text")
    body: str = Field(..., description="The main body of the letter")
    closing_supplication: str = Field(..., description="The closing supplication text")
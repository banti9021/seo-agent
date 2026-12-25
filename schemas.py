from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, HttpUrl

class ClientBase(BaseModel):
    client_name: str = Field(min_length=2, max_length=150)
    company_name: str | None = None
    website_url: HttpUrl
    business_niche: str = Field(min_length=2, max_length=200)
    business_description: str | None = None
    target_country: str | None = None
    target_city: str | None = None
    target_keywords: list[str] = Field(default_factory=list)
    primary_keywords: list[str] = Field(default_factory=list)
    secondary_keywords: list[str] = Field(default_factory=list)
    target_landing_pages: list[str] = Field(default_factory=list)
    preferred_anchor_text: list[str] = Field(default_factory=list)
    competitor_websites: list[str] = Field(default_factory=list)
    brand_guidelines: str | None = None
    contact_information: str | None = None

class ClientCreate(ClientBase):
    pass

class ClientUpdate(BaseModel):
    client_name: str | None = Field(default=None, min_length=2, max_length=150)
    company_name: str | None = None
    website_url: HttpUrl | None = None
    business_niche: str | None = None
    business_description: str | None = None
    target_country: str | None = None
    target_city: str | None = None
    target_keywords: list[str] | None = None
    primary_keywords: list[str] | None = None
    secondary_keywords: list[str] | None = None
    target_landing_pages: list[str] | None = None
    preferred_anchor_text: list[str] | None = None
    competitor_websites: list[str] | None = None
    brand_guidelines: str | None = None
    contact_information: str | None = None

class ClientRead(ClientBase):
    id: int
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)

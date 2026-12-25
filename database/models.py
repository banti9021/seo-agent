from datetime import datetime, timezone
from sqlalchemy import DateTime, Integer, String, Text, JSON
from sqlalchemy.orm import Mapped, mapped_column
from database.db import Base

class Client(Base):
    __tablename__ = "clients"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    client_name: Mapped[str] = mapped_column(String(150), nullable=False, index=True)
    company_name: Mapped[str | None] = mapped_column(String(200), nullable=True)
    website_url: Mapped[str] = mapped_column(String(500), nullable=False)
    business_niche: Mapped[str] = mapped_column(String(200), nullable=False)
    business_description: Mapped[str | None] = mapped_column(Text, nullable=True)
    target_country: Mapped[str | None] = mapped_column(String(100), nullable=True)
    target_city: Mapped[str | None] = mapped_column(String(100), nullable=True)
    target_keywords: Mapped[list] = mapped_column(JSON, default=list, nullable=False)
    primary_keywords: Mapped[list] = mapped_column(JSON, default=list, nullable=False)
    secondary_keywords: Mapped[list] = mapped_column(JSON, default=list, nullable=False)
    target_landing_pages: Mapped[list] = mapped_column(JSON, default=list, nullable=False)
    preferred_anchor_text: Mapped[list] = mapped_column(JSON, default=list, nullable=False)
    competitor_websites: Mapped[list] = mapped_column(JSON, default=list, nullable=False)
    brand_guidelines: Mapped[str | None] = mapped_column(Text, nullable=True)
    contact_information: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc), nullable=False
    )

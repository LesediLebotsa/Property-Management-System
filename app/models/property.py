from datetime import datetime, timezone
from sqlalchemy import DateTime, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base
from app.models.unit import Unit


class Property(Base):
    __tablename__ = "properties"

    property_id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
    )
    property_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    property_address: Mapped[str] = mapped_column(
        String(250),
        nullable=False
    )

    description: Mapped[str] = mapped_column(
        Text,
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc), # lambda -> anonymous function so each record gets its own timestamp
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    #Relationships
    units: Mapped[list["Unit"]] =relationship(
        back_populates="property",
    )


from datetime import datetime, timezone
from sqlalchemy import ( DateTime, ForeignKey, String, Text, UniqueConstraint)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base
from app.models.property import Property


class Unit(Base):
    __tablename__ = "units"

    __table_args__ = (
        UniqueConstraint(
            "property_id",
            "unit_number",
            name="uq_units_property_unit_number"
        ),
    )

    unit_id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    property_id: Mapped[int] = mapped_column(
        ForeignKey("properties.property_id"),
        nullable=False
    )

    unit_number: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    # Relationships
    property: Mapped["Property"] = relationship(
        back_populates="units"
    )

    leases: Mapped[list["Lease"]] = relationship(
        back_populates="unit"
    )
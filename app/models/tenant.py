from datetime import datetime, timezone
from sqlalchemy import Boolean, DateTime, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base


class Tenant(Base):
    __tablename__ = "tenants"

    tenant_id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    first_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    surname: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    phone_number: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    whatsapp_number: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True
    )

    email: Mapped[str | None] = mapped_column(
        String(150)
    )

    identification_number: Mapped[str | None] = mapped_column(
        String(30)
    )

    emergency_contact: Mapped[str | None] = mapped_column(
        String(100)
    )

    whatsapp_consent: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )

    whatsapp_consent_date: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True)
    )

    notes: Mapped[str | None] = mapped_column(
        Text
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
    leases: Mapped[list["Lease"]] = relationship(
        back_populates="tenant"
    )

    payments: Mapped[list["Payment"]] = relationship(
        back_populates="tenant"
    )

    notifications: Mapped[list["Notification"]] = relationship(
        back_populates="tenant"
    )
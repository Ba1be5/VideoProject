from app.database import Base, stx, intpk
from datetime import datetime
from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import Text, DateTime

class Videos(Base):
    __tablename__ = "videos"

    id: Mapped[intpk]
    title: Mapped[stx]
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable= True
    )
    filename: Mapped[stx]
    object_name: Mapped[str | None] = mapped_column(
        nullable=True
    )

    uid: Mapped[intpk]
    status: Mapped[str] = mapped_column(
        default = "uploaded"
    )
    created_at: Mapped[datetime] = mapped_column(
        default = datetime.now
    )
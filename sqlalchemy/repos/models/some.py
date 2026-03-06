from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from repos.models.base import Base


class Some(Base):
    __tablename__ = "some"

    uuid: Mapped[str] = mapped_column(String, primary_key=True)

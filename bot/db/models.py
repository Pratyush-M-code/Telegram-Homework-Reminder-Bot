from datetime import datetime

from sqlalchemy import String
from sqlalchemy import ForeignKey
from sqlalchemy import DateTime
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.orm import relationship

class Base(DeclarativeBase):
    pass

class HomeworkItem(Base):
    __tablename__ = "homework_items"

    id: Mapped[int] = mapped_column(primary_key=True)
    subject: Mapped[str] = mapped_column(String(4)) # Math, Phy, Chem
    task: Mapped[str] = mapped_column(String(6)) # Module, Test, DPP
    specific: Mapped[str] = mapped_column(String(50))
    due_date: Mapped[datetime] = mapped_column(DateTime)
    added_by : Mapped[int] = mapped_column()
    created_at : Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    done: Mapped[bool] = mapped_column(default=False)

    def __repr__(self):
        return f"<This {self.subject!r} task of {self.task!r} is due on {self.due_date}>"

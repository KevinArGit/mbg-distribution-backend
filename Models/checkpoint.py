from sqlalchemy import Column, String
from .base import Base, generate_uuid

class Checkpoint(Base):
    __tablename__ = "checkpoints"

    checkpoint_id = Column(String, primary_key=True, default=generate_uuid)
    name = Column(String, nullable=False, unique=True)   # warehouse, kitchen, school
    location = Column(String, nullable=True)


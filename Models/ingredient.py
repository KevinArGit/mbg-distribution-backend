from sqlalchemy import Column, String
from .base import Base, generate_uuid

class Ingredient(Base):
    __tablename__ = "ingredients"

    ingredient_id = Column(String, primary_key=True, default=generate_uuid)
    name = Column(String, nullable=False, unique=True)
    unit = Column(String, nullable=False)   # e.g., kg, liters


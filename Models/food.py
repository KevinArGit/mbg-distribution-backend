from sqlalchemy import Column, String, Text
from .base import Base, generate_uuid

class FoodItem(Base):
    __tablename__ = "food_items"

    food_id = Column(String, primary_key=True, default=generate_uuid)
    name = Column(String, nullable=False, unique=True)
    description = Column(Text, nullable=True)


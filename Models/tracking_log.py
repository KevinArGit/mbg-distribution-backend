from sqlalchemy import Column, String, Float, DateTime, Enum, ForeignKey
from datetime import datetime
import enum
from .base import Base, generate_uuid

class ItemType(enum.Enum):
    ingredient = "ingredient"
    food = "food"

class ActionType(enum.Enum):
    received = "received"
    stored = "stored"
    processed = "processed"
    consumed = "consumed"
    moved = "moved"

class TrackingLog(Base):
    __tablename__ = "tracking_logs"

    log_id = Column(String, primary_key=True, default=generate_uuid)
    checkpoint_id = Column(String, ForeignKey("checkpoints.checkpoint_id"), nullable=False)
    item_type = Column(Enum(ItemType), nullable=False)
    item_id = Column(String, nullable=False)   # links to Ingredient/FoodItem by ID
    action = Column(Enum(ActionType), nullable=False)
    quantity = Column(Float, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
    sync_status = Column(String, default="synced")   # synced once uploaded


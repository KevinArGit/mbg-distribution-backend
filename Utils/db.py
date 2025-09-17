from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from Models.base import Base
from config import Config

engine = create_engine(Config.DATABASE_URI, echo=False, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

def init_db():
    # Import all models so Base.metadata.create_all can see them
    from Models.checkpoint import Checkpoint
    from Models.ingredient import Ingredient
    from Models.food import FoodItem
    from Models.tracking_log import TrackingLog

    Base.metadata.create_all(bind=engine)


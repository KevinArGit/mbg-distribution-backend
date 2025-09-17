import uuid
from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, String

Base = declarative_base()

def generate_uuid():
    return str(uuid.uuid4())

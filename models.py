from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base


db = create_engine("sqlite:///test.db")

Base = declarative_base()

class Usuario(Base):
    __tablename__ = "usuarios"
    
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
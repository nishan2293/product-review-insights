from sqlalchemy import Column, Integer, String, Float
from .db import Base

class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(String)
    review_text = Column(String)
    sentiment_label = Column(String)
    sentiment_score = Column(Float)
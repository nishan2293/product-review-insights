from .db import SessionLocal
from .models import Review
db = SessionLocal()

sample_review = Review(
    product_id="B08XXXXXX",
    review_text="The battery life is amazing, but design is poor.",
    sentiment_label="POSITIVE",
    sentiment_score=0.95
)

db.add(sample_review)
db.commit()
db.close()
print("Sample Review Inserted!")

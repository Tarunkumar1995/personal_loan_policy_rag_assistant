from database.connection import Base, engine
from database.models import ChatMessage

Base.metadata.create_all(engine)

print("Chat history table created successfully!")
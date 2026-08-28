from database import engine, Base
from models.video import Videos

Base.metadata.create_all(engine)

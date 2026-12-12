import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# sudo -u postgres psql

load_dotenv()
DB_URL = os.environ["DB_URL"]

engine = create_engine(DB_URL)

session = sessionmaker(autocommit=False, autoflush=False, bind=engine)

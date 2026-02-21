
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
import os
from urllib.parse import quote_plus

# Prefer a full DATABASE_URL if the environment provides one (assumed already encoded if needed)
env_db_url = os.getenv("DATABASE_URL")
if env_db_url:
	db_url = env_db_url
else:
	# Build the URL from components and percent-encode the password so special chars (like @)
	# don't break the URL parsing. Example: password 'admin123@@' -> 'admin123%40%40'
	DB_USER = os.getenv("DB_USER", "yourUsername")
	DB_PASSWORD = os.getenv("DB_PASSWORD", "yourDBpassword")
	DB_HOST = os.getenv("DB_HOST", "localhost")
	DB_PORT = os.getenv("DB_PORT", "5432")
	DB_NAME = os.getenv("DB_NAME", "yourDBname")

	safe_password = quote_plus(DB_PASSWORD)
	db_url = f"postgresql+psycopg2://{DB_USER}:{safe_password}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# Create the engine. Set `future=True` for SQLAlchemy 1.4+ style and keep echo=False by default.
engine = create_engine(db_url, echo=False, future=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

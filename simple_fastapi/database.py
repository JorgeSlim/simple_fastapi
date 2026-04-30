from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# --- Database Configuration Variables ---
DB_USER = "root"
DB_PASSWORD = 160892
DB_HOST = "localhost"
DB_PORT = "3306"
DB_NAME = "test_db"

# Construct the connection string using f-strings
# We use pymysql as the driver
SQLALCHEMY_DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# --- SQLAlchemy Setup ---
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    # pool_pre_ping helps recover from "MySQL server has gone away" errors
    pool_pre_ping=True 
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Dependency to get the database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
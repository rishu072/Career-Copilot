import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv()

# Read database config
DB_HOST = os.getenv("DB_HOST", "")
DB_PORT = os.getenv("DB_PORT", "4000")
DB_USER = os.getenv("DB_USERNAME", "").strip("'\"")
DB_PASS = os.getenv("DB_PASSWORD", "").strip("'\"")
DB_NAME = os.getenv("DB_DATABASE", "test").strip("'\"")

# Use TiDB if DB_HOST is set, otherwise SQLite
if DB_HOST:
    DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    try:
        engine = create_engine(DATABASE_URL, connect_args={"ssl": {"ssl": True}}, pool_pre_ping=True)
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        print("[DB] Connected to TiDB Cloud")
    except Exception as e:
        print(f"[DB] TiDB failed: {e} -- using SQLite")
        engine = create_engine("sqlite:///career_copilot.db")
else:
    engine = create_engine("sqlite:///career_copilot.db")
    print("[DB] Using SQLite")

Session = sessionmaker(bind=engine)
Base = declarative_base()


def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()


def init_db():
    import models  # registers tables
    Base.metadata.create_all(bind=engine)
    print("[DB] Tables ready")
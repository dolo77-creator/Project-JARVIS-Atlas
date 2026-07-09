"""
Project JARVIS

Atlas Database Session
"""

from pathlib import Path
import os

from dotenv import load_dotenv

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from .base import Base

#
# Import every ORM model so SQLAlchemy registers them.
#

from .models import Project
from .models import Knowledge
from .models import Decision
from .models import Conversation


#
# Always load the .env from the Atlas project root.
#

ROOT = Path(__file__).resolve().parents[2]

ENV_FILE = ROOT / ".env"

load_dotenv(dotenv_path=ENV_FILE)


HOST = os.getenv("ATLAS_DB_HOST")
PORT = os.getenv("ATLAS_DB_PORT")
DATABASE = os.getenv("ATLAS_DB_NAME")
USER = os.getenv("ATLAS_DB_USER")
PASSWORD = os.getenv("ATLAS_DB_PASSWORD")


#
# Validate configuration.
#

missing = []

if not HOST:
    missing.append("ATLAS_DB_HOST")

if not PORT:
    missing.append("ATLAS_DB_PORT")

if not DATABASE:
    missing.append("ATLAS_DB_NAME")

if not USER:
    missing.append("ATLAS_DB_USER")

if not PASSWORD:
    missing.append("ATLAS_DB_PASSWORD")

if missing:

    raise RuntimeError(

        "Missing Atlas configuration: "
        + ", ".join(missing)

    )


print()

print("Atlas Configuration")
print("-" * 40)

print(f"Host      : {HOST}")
print(f"Port      : {PORT}")
print(f"Database  : {DATABASE}")
print(f"User      : {USER}")
print(f"Password  : {'Loaded' if PASSWORD else 'Missing'}")

print()


DATABASE_URL = (
    f"postgresql+psycopg://"
    f"{USER}:{PASSWORD}"
    f"@{HOST}:{PORT}/{DATABASE}"
)


engine = create_engine(

    DATABASE_URL,

    echo=False,

    future=True,

)


#
# Automatically create any missing tables.
#

Base.metadata.create_all(bind=engine)


SessionLocal = sessionmaker(

    bind=engine,

    autoflush=False,

    autocommit=False,

)
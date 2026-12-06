import os
from sqlalchemy import create_engine


def get_engine():
    host = os.getenv("DB_HOST", "host")
    port = int(os.getenv("DB_PORT", 3306))
    user = os.getenv("DB_USER", "root")
    password = os.getenv("DB_PASSWORD", "")
    db_name = os.getenv("DB_NAME", "cart2insights")

    url = f"mysql+pymysql://{user}:{password}@{host}:{port}/{db_name}"

    return create_engine(url)
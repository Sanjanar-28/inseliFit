from sqlalchemy import text
from app.core.database import engine

try:
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT current_database(), version()")
        )

        database_name, postgres_version = result.fetchone()

        print("Database connection successful!")
        print("Connected database:", database_name)
        print("PostgreSQL:", postgres_version.split(",")[0])

except Exception as error:
    print("Database connection failed!")
    print(error)
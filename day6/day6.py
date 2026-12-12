
import mysql.connector
from dotenv import dotenv_values
from pathlib import Path

env_file = Path(__file__).resolve().with_name(".env")

if not env_file.is_file():
    raise SystemExit(f".env file is not found at {env_file}")

config = dotenv_values(env_file)

required = ("DB_USER", "DB_PASSWORD", "DB_NAME")
missing = [key for key in required if not config.get(key)]

if missing:
    raise SystemExit(f"Missing or empty settings in .env: {', '.join(missing)}")

try:
    with mysql.connector.connect(
        host=config.get("DB_HOST"),
        port=int(config.get("DB_PORT", 3306)),
        user=config["DB_USER"],
        password=config["DB_PASSWORD"],
        database=config["DB_NAME"],
    ) as connection:

        print("1.MYSQL connection Successful")

        with connection.cursor() as cursor:

            cursor.execute("SELECT DATABASE()")
            database = cursor.fetchone()
            print(f"2.Connected to database: {database}")

            cursor.execute("SHOW TABLES")
            tables = cursor.fetchall()
            print(f"3.Tables fetched: {tables}")

except mysql.connector.Error as error:
    print(f"MYSQL Error: {error}")

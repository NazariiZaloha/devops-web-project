import os
import time
import psycopg2
from flask import Flask

app = Flask(__name__)


def check_database():
    for attempt in range(10):
        try:
            connection = psycopg2.connect(
                host=os.getenv("DB_HOST", "database"),
                database=os.getenv("POSTGRES_DB"),
                user=os.getenv("POSTGRES_USER"),
                password=os.getenv("POSTGRES_PASSWORD"),
                connect_timeout=3
            )
            connection.close()
            return True
        except psycopg2.OperationalError:
            print(f"Database connection attempt {attempt + 1}/10 failed")
            time.sleep(3)
    return False


@app.route("/")
def home():
    if check_database():
        return """
        <h1>DevOps Web Application</h1>
        <p>Flask application is running!</p>
        <p>Database connection: OK</p>
        """
    return "Database connection: FAILED", 503


@app.route("/health")
def health():
    return {
        "status": "healthy",
        "version": "1.0.2"
    }, 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

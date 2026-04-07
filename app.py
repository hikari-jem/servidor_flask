from flask import Flask
import mysql.connector
import os

app = Flask(__name__)

def get_connection():
    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DB")
    )

@app.route("/")
def hello():
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT 'Hola inventarios'")
        result = cursor.fetchone()

        cursor.close()
        conn.close()

        return result[0]

    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
"""An API for handling marine experiments."""

from datetime import datetime

from flask import Flask, jsonify, request
from psycopg2 import sql

from database_functions import get_db_connection, get_experiments


app = Flask(__name__)

"""
For testing reasons; please ALWAYS use this connection. 

- Do not make another connection in your code
- Do not close this connection

If you do not understand this instructions; as a coach to explain
"""
conn = get_db_connection("marine_experiments")


@app.get("/")
def home():
    """Returns an informational message."""
    return jsonify({
        "designation": "Project Armada",
        "resource": "JSON-based API",
        "status": "Classified"
    })


@app.get("/experiment")
def experiment():
    """It gives their employees easy access to the experiments."""
    experiment_type = request.args.get("experiment_type")
    score = request.args.get("score")

    if experiment_type:
        if experiment_type not in [None, 'intelligence', 'obedience', 'aggression']:
            return {"error": "Invalid value for experiment type parameter"}, 400
    if score:
        if not score.isnumeric():
            return {"error": "Invalid value for score parameter"}, 400

    conn = get_db_connection("marine_experiments")
    experiment_output = get_experiments(
        conn, experiment_type=experiment_type, score=score), 200

    if not experiment_output:
        return []
    else:
        return experiment_output


if __name__ == "__main__":
    app.config["DEBUG"] = True
    app.config["TESTING"] = True

    app.run(port=8000, debug=True)

    conn.close()

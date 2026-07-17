"""Functions that interact with the database."""

from psycopg2 import connect
from psycopg2.extras import RealDictCursor
from psycopg2.extensions import connection


def get_db_connection(dbname,
                      password="postgres") -> connection:
    """Returns a DB connection."""

    return connect(dbname=dbname,
                   host="localhost",
                   port=5432,
                   password=password,
                   cursor_factory=RealDictCursor)


def get_experiments(conn: connection, experiment_type: str = None, score: int = None) -> list[dict]:
    """It returns an experiment."""
    with conn.cursor() as cursor:
        query = """
        SELECT TO_CHAR(experiment_date, 'YYYY-mm-dd') as experiment_date,
        experiment_id,
        et.type_name as experiment_type, 
        ROUND(((score * 100) /et.max_score), 2) AS score,
        sp.species_name as species, 
        e.subject_id FROM experiment AS e
        JOIN experiment_type AS et
        ON e.experiment_type_id = et.experiment_type_id
        JOIN subject as s
        ON s.subject_id = e.subject_id
        JOIN species AS sp
        ON sp.species_id = s.species_id
        
        """
        if experiment_type and score:
            query += """
            WHERE type_name = %(experiment_type)s
            AND score > %(score)s
            ;
            """
        elif experiment_type:
            query += """
            WHERE type_name = %(experiment_type)s
            ;
            """
        elif score:
            query += """
            WHERE score > %(score)s
            ;
            """
        query += " ORDER BY experiment_date DESC"
        cursor.execute(
            query, {'score': score, 'experiment_type': experiment_type})
        rows = cursor.fetchall()

    return rows

import os
import sqlite3
from contextlib import contextmanager

from question import Question

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "quiz.db")


@contextmanager
def transaction():
    """Ouvre une connexion, valide si tout va bien, annule sinon."""
    connection = sqlite3.connect(DB_PATH)
    connection.isolation_level = None  # transactions gérées à la main
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()
    try:
        cursor.execute("begin immediate")
        yield cursor
        cursor.execute("commit")
    except Exception:
        if connection.in_transaction:
            cursor.execute("rollback")
        raise
    finally:
        connection.close()


def insert_question(question):
    """Insère la question et retourne son identifiant."""
    with transaction() as cursor:
        count = cursor.execute("select count(*) from Question").fetchone()[0]
        if question.position > count + 1:
            raise ValueError(f"position doit être comprise entre 1 et {count + 1}")

        # Décale les questions à partir de la position demandée
        cursor.execute(
            "update Question set position = position + 1 where position >= ?",
            (question.position,),
        )
        cursor.execute(
            "insert into Question (position, title, text, image) values (?, ?, ?, ?)",
            (question.position, question.title, question.text, question.image),
        )
        return cursor.lastrowid


def question_from_row(row):
    """Ligne d'un select -> objet Question."""
    return Question(row["position"], row["title"], row["text"], row["image"], row["id"])
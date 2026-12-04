import os
import sqlite3
from contextlib import contextmanager

from question import Answer, Question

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
        question_id = cursor.lastrowid
        insert_answers(cursor, question_id, question.possible_answers)
        return question_id


def insert_answers(cursor, question_id, answers):
    """Insère les réponses en conservant leur ordre."""
    for position, answer in enumerate(answers, start=1):
        cursor.execute(
            "insert into Answer (question_id, position, text, is_correct) values (?, ?, ?, ?)",
            (question_id, position, answer.text, int(answer.is_correct)),
        )


def get_question_by_id(question_id):
    """Retourne la Question, ou None si elle n'existe pas."""
    with transaction() as cursor:
        row = cursor.execute("select * from Question where id = ?", (question_id,)).fetchone()
        return load_question(cursor, row)


def get_question_by_position(position):
    """Retourne la Question à cette position, ou None si elle n'existe pas."""
    with transaction() as cursor:
        row = cursor.execute("select * from Question where position = ?", (position,)).fetchone()
        return load_question(cursor, row)


def load_question(cursor, row):
    """Complète une ligne Question avec ses réponses."""
    if row is None:
        return None
    question = question_from_row(row)
    rows = cursor.execute(
        "select * from Answer where question_id = ? order by position", (question.id,)
    ).fetchall()
    question.possible_answers = [
        Answer(r["text"], bool(r["is_correct"]), r["id"]) for r in rows
    ]
    return question


def question_from_row(row):
    """Ligne d'un select -> objet Question."""
    return Question(row["position"], row["title"], row["text"], row["image"], row["id"])


def delete_question(question_id):
    """Supprime la question et ses réponses. Retourne False si elle n'existe pas."""
    with transaction() as cursor:
        row = cursor.execute("select position from Question where id = ?", (question_id,)).fetchone()
        if row is None:
            return False
        cursor.execute("delete from Answer where question_id = ?", (question_id,))
        cursor.execute("delete from Question where id = ?", (question_id,))
        # Referme le trou laissé dans l'ordre des questions
        cursor.execute(
            "update Question set position = position - 1 where position > ?",
            (row["position"],),
        )
        return True


def delete_all_questions():
    """Supprime toutes les questions et leurs réponses."""
    with transaction() as cursor:
        cursor.execute("delete from Answer")
        cursor.execute("delete from Question")


def update_question(question_id, question):
    """Remplace la question et ses réponses, en la déplaçant si besoin.
    Retourne False si elle n'existe pas."""
    with transaction() as cursor:
        row = cursor.execute("select position from Question where id = ?", (question_id,)).fetchone()
        if row is None:
            return False

        old, new = row["position"], question.position
        count = cursor.execute("select count(*) from Question").fetchone()[0]
        if new > count:
            raise ValueError(f"position doit être comprise entre 1 et {count}")

        if new < old:
            # La question monte : celles entre new et old descendent d'un cran
            cursor.execute(
                "update Question set position = position + 1 where position >= ? and position < ?",
                (new, old),
            )
        elif new > old:
            # La question descend : celles entre old et new remontent d'un cran
            cursor.execute(
                "update Question set position = position - 1 where position > ? and position <= ?",
                (old, new),
            )

        cursor.execute(
            "update Question set position = ?, title = ?, text = ?, image = ? where id = ?",
            (new, question.title, question.text, question.image, question_id),
        )
        cursor.execute("delete from Answer where question_id = ?", (question_id,))
        insert_answers(cursor, question_id, question.possible_answers)
        return True
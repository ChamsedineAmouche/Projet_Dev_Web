from datetime import datetime

from question_db import transaction


def add_participation(data):
    """Vérifie les réponses, calcule le score et enregistre la participation.
    Lève ValueError si les données sont invalides."""
    if not isinstance(data, dict):
        raise ValueError("Corps JSON manquant ou invalide")

    player_name = data.get("playerName")
    if not isinstance(player_name, str) or not player_name.strip():
        raise ValueError("playerName est obligatoire")

    answers = data.get("answers")
    if not isinstance(answers, list):
        raise ValueError("answers doit être une liste")

    with transaction() as cursor:
        questions = cursor.execute("select id from Question order by position").fetchall()
        if not questions:
            raise ValueError("Le quiz ne contient aucune question")
        if len(answers) != len(questions):
            raise ValueError(f"Il faut exactement {len(questions)} réponses")

        summaries = []
        for question, chosen in zip(questions, answers):
            rows = cursor.execute(
                "select is_correct from Answer where question_id = ? order by position",
                (question["id"],),
            ).fetchall()
            if type(chosen) is not int or not 1 <= chosen <= len(rows):
                raise ValueError("Numéro de réponse invalide")
            correct = next(i for i, row in enumerate(rows, start=1) if row["is_correct"])
            summaries.append({"correctAnswerPosition": correct, "wasCorrect": chosen == correct})

        score = sum(summary["wasCorrect"] for summary in summaries)
        cursor.execute(
            "insert into Participation (player_name, score, date) values (?, ?, ?)",
            (player_name.strip(), score, datetime.now().strftime("%d/%m/%Y %H:%M:%S")),
        )

    return {"playerName": player_name.strip(), "score": score, "answersSummaries": summaries}


def delete_all_participations():
    with transaction() as cursor:
        cursor.execute("delete from Participation")


def get_quiz_summary():
    """Nombre de questions et scores, du meilleur au moins bon."""
    with transaction() as cursor:
        size = cursor.execute("select count(*) from Question").fetchone()[0]
        rows = cursor.execute(
            "select player_name, score, date from Participation order by score desc, id"
        ).fetchall()
    scores = [
        {"playerName": row["player_name"], "score": row["score"], "date": row["date"]}
        for row in rows
    ]
    return {"size": size, "scores": scores}
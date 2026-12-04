"""Génère une base vide. Attention : efface toutes les données existantes."""
from question_db import transaction

STATEMENTS = (
    "drop table if exists Answer",
    "drop table if exists Question",
    "drop table if exists Participation",
    """
    create table Question (
        id       integer primary key autoincrement,
        position integer not null,
        title    text not null,
        text     text not null,
        image    text not null default ''
    )
    """,
    """
    create table Answer (
        id          integer primary key autoincrement,
        question_id integer not null references Question(id),
        position    integer not null,
        text        text not null,
        is_correct  integer not null
    )
    """,
    """
    create table Participation (
        id          integer primary key autoincrement,
        player_name text not null,
        score       integer not null,
        date        text not null
    )
    """,
)


def rebuild_database():
    with transaction() as cursor:
        for statement in STATEMENTS:
            cursor.execute(statement)


if __name__ == "__main__":
    rebuild_database()
    print("Base de données reconstruite")
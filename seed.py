import sqlite3
from random import randint, choice
from faker import Faker

NUMBER_USERS = 10
NUMBER_TASKS = 30

fake = Faker()

def main():
    with sqlite3.connect('tasks.db') as con:
        cur = con.cursor()
        cur.execute("PRAGMA foreign_keys = ON")

        cur.executemany(
            "INSERT INTO status (name) VALUES (?)",
            [('new',), ('in progress',), ('completed',)]
        )

        users = [(fake.name(), fake.unique.email())
                 for _ in range(NUMBER_USERS)]
        cur.executemany(
            "INSERT INTO users (fullname, email) VALUES (?, ?)", users
        )

        tasks = [
            (
                fake.sentence(nb_words=4)[:100],
                choice([fake.text(), None]),
                randint(1, 3),
                randint(1, NUMBER_USERS),
            )
            for _ in range(NUMBER_TASKS)
        ]
        cur.executemany(
            "INSERT INTO tasks (title, description, status_id, user_id) "
            "VALUES (?, ?, ?, ?)",
            tasks
        )

        con.commit()


if __name__ == "__main__":
    main()
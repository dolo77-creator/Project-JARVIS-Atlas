"""
Project JARVIS

Database Schema Test
"""

from sqlalchemy import inspect

from atlas.db.session import engine


def main():

    inspector = inspect(engine)

    print()

    print("Atlas Database Schema")

    print("-" * 40)

    print()

    tables = sorted(inspector.get_table_names())

    for table in tables:

        print(table)

    print()

    if "conversations" in tables:

        print("✓ Conversation table exists")

    else:

        print("✗ Conversation table missing")


if __name__ == "__main__":

    main()
"""
Project JARVIS

Conversation Memory Test
"""

from atlas import Atlas


def main():

    atlas = Atlas()

    print()
    print("Conversation Memory Test")
    print("-" * 40)
    print()

    atlas.memory.conversations.add(

        speaker="Chief",

        message="Good morning, JARVIS."

    )

    atlas.memory.conversations.add(

        speaker="JARVIS",

        message="Good morning, Chief."

    )

    history = atlas.memory.conversations.history(10)

    for item in reversed(history):

        print(

            f"{item.speaker}: {item.message}"

        )

    atlas.close()


if __name__ == "__main__":

    main()
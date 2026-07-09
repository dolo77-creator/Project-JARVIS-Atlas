"""
Project JARVIS

Atlas SDK Memory Test
"""

from atlas import Atlas


def main():

    atlas = Atlas()

    print()

    print("Atlas SDK Memory Test")

    print("-" * 40)

    print()

    atlas.memory.remember(

        category="Preferences",

        key="Preferred Shell",

        value="PowerShell",

    )

    memory = atlas.memory.recall(

        "Preferred Shell"

    )

    print("Recall")

    print(memory.key)

    print(memory.value)

    print()

    print("Search")

    results = atlas.memory.search("Power")

    for item in results:

        print(

            item.category,

            item.key,

            "=",

            item.value,

        )

    atlas.close()


if __name__ == "__main__":

    main()
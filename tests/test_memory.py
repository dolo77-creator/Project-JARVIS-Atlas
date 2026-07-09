"""
Project JARVIS

Atlas Memory Test
"""

from atlas.memory import memory


def main():

    print()

    print("Atlas Memory Test")

    print("-" * 40)

    print()

    memory.remember(

        category="Preferences",

        key="Preferred Shell",

        value="PowerShell",

    )

    result = memory.recall(

        "Preferred Shell"

    )

    print("Recall")

    print(result.key)

    print(result.value)

    print()

    print("Search")

    results = memory.search("Power")

    for item in results:

        print(

            item.category,

            item.key,

            "=",

            item.value,

        )


if __name__ == "__main__":

    main()
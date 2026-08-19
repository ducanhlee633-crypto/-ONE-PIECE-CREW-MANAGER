
from tabulate import tabulate
import csv
import os

CHARACTERS_FILE = "characters.csv"
CREWS_FILE = "crews.csv"

CHARACTER_FIELDS = ["Name", "Age", "Bounty"]
CREW_FIELDS = ["Crew_name", "Captain", "Members"]


class Pirate:
    def __init__(self, name, age, bounty):
        self.name = name
        self.age = age
        self.bounty = bounty

    def save_infor(self):
        with open(CHARACTERS_FILE, "a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=["Name", "Age", "Bounty"]
            )

            if os.path.getsize(CHARACTERS_FILE) == 0:
                writer.writeheader()

            writer.writerow({
                "Name": self.name,
                "Age": self.age,
                "Bounty": self.bounty
            })


class Crew:
    def __init__(self, crew_name, captain):
        self.crew_name = crew_name
        self.captain = captain
        self.members = []

    def save_infor(self):
        with open(CREWS_FILE, "a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=CREW_FIELDS
            )

            if os.path.getsize(CREWS_FILE) == 0:
                writer.writeheader()

            writer.writerow({
                "Crew_name": self.crew_name,
                "Captain": self.captain,
                "Members": ", ".join(self.members)
            })


def load_characters():
    if not os.path.exists(CHARACTERS_FILE):
        return []

    with open(CHARACTERS_FILE, "r", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def load_crews():
    if not os.path.exists(CREWS_FILE):
        return []

    with open(CREWS_FILE, "r", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def write_crews(rows):
    with open(CREWS_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=CREW_FIELDS)
        writer.writerows(rows)


def dashboard():
    data = [
        ["1. Create Pirate"],
        ["2. Create Crew"],
        ["3. Add Pirate to Crew"],
        ["4. Remove Pirate from Crew"],
        ["5. Show Crew"],
        ["6. Show All Crews"],
        ["7. Find Highest Bounty"],
        ["8. Find Pirate"],
        ["9. Delete Pirate"],
        ["10. Exit"],
    ]

    print(
        tabulate(
            data,
            headers=["🏴‍☠️ ONE PIECE CREW MANAGER"],
            tablefmt="grid"
        )
    )


def add_pirate():
    name = input("Name: ").strip().lower()

    age = int(input("Age: "))
    bounty = int(input("Bounty: "))

    pirate = Pirate(name, age, bounty)
    pirate.save_infor()

    print(f"Saved {name.capitalize()} successfully.")


def create_crew():
    crew_name = input("Crew Name: ").strip().lower()
    captain = input("Captain: ").strip().lower()

    characters = load_characters()

    if captain not in [row["Name"] for row in characters]:
        print("Captain does not exist.")
        return

    crews = load_crews()

    Crew(crew_name, captain).save_infor()

    print(f"Crew {crew_name.capitalize()} created.")


def add_pirate_to_crew():
    crew_name = input("Crew Name: ").strip().lower()
    pirate_name = input("Pirate Name: ").strip().lower()

    crews = load_crews()

    crew = next(
        (row for row in crews if row["Crew_name"] == crew_name),
        None
    )

    if not crew:
        print("Crew not found.")
        return

    pirates = load_characters()

    if pirate_name not in [row["Name"] for row in pirates]:
        print("Pirate not found.")
        return

    members = crew.get("Members", "").split(",")

    if pirate_name in members:
        print("Pirate already belongs to this crew.")
        return

    members.append(pirate_name)

    crew["Members"] = ", ".join(members)

    write_crews(crews)

    print(f"{pirate_name.capitalize()} joined {crew_name.capitalize()}.")


def remove_pirate_from_crew():
    crew_name = input("Crew Name: ").strip().lower()
    pirate_name = input("Pirate Name: ").strip().lower()

    crews = load_crews()

    crew = next(
        (row for row in crews if row["Crew_name"] == crew_name),
        None
    )

    if crew is None:
        print("Crew not found.")
        return

    members = crew.get("Members", "").split(",")

    if pirate_name not in members:
        print("Pirate is not in this crew.")
        return

    members.remove(pirate_name)

    crew["Members"] = ",".join(members)

    write_crews(crews)

    print("Pirate removed.")


def show_crew():
    crew_name = input("Crew Name: ").strip().lower()

    crews = load_crews()

    crew = next(
        (row for row in crews if row["Crew_name"] == crew_name),
        None
    )

    if crew is None:
        print("Crew not found.")
        return

    members = crew.get("Members", "").split(",")

    data = [
        ["Crew", crew["Crew_name"].capitalize()],
        ["Captain", crew["Captain"].capitalize()],
        [
            "Members",
            ", ".join(
                member.capitalize()
                for member in members
                if member
            )
        ]
    ]

    print(tabulate(data, tablefmt="grid"))


def show_all_crews():
    crews = load_crews()

    if len(crews) == 0:
        print("No crews found.")
        return

    data = []

    for crew in crews:
        members = crew.get("Members", "").split(",")

        data.append([
            crew["Crew_name"].capitalize(),
            crew["Captain"].capitalize(),
            len(members)
        ])

    print(
        tabulate(
            data,
            headers=["Crew", "Captain", "Members"],
            tablefmt="grid"
        )
    )


def find_highest_bounty():
    characters = load_characters()

    if not characters:
        print("No pirates found.")
        return

    highest = max(
        characters,
        key=lambda pirate: pirate["Bounty"]
    )

    print(
        tabulate(
            [[
                highest["Name"].capitalize(),
                highest["Age"],
                highest["Bounty"]
            ]],
            headers=["Name", "Age", "Bounty"],
            tablefmt="grid"
        )
    )


def find_pirate():
    name = input("Pirate Name: ").strip().lower()

    pirates = load_characters()

    pirate = next(
        (row for row in pirates if row["Name"] == name),
        None
    )

    if pirate:
        print(
            tabulate(
                [[
                    pirate["Name"].capitalize(),
                    pirate["Age"],
                    pirate["Bounty"]
                ]],
                headers=["Name", "Age", "Bounty"],
                tablefmt="grid"
            )
        )
    else:
        print("Pirate not found.")


def delete_pirate():
    name = input("Pirate Name: ").strip().lower()

    pirates = load_characters()

    pirates = [
        pirate
        for pirate in pirates
        if pirate["Name"] != name
    ]

    with open(
        CHARACTERS_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=CHARACTER_FIELDS
        )

        writer.writeheader()
        writer.writerows(pirates)

    print("Pirate deleted.")


def main():
    while True:
        dashboard()

        try:
            choice = int(input("Choose: "))
        except ValueError:
            print("Invalid input.")
            continue

        if choice == 1:
            add_pirate()

        elif choice == 2:
            create_crew()

        elif choice == 3:
            add_pirate_to_crew()

        elif choice == 4:
            remove_pirate_from_crew()

        elif choice == 5:
            show_crew()

        elif choice == 6:
            show_all_crews()

        elif choice == 7:
            find_highest_bounty()

        elif choice == 8:
            find_pirate()

        elif choice == 9:
            delete_pirate()

        elif choice == 10:
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")

        print()


if __name__ == "__main__":
    main()


from tabulate import tabulate
import csv
import os

CHARACTERS_FILE = "characters.csv"
CREWS_FILE = "crews.csv"
CREW_FIELDS = ["Crew_name", "Captain", "Members"]


class Pirate:
    def __init__(self, name, age, bounty):
        self.name = name
        self.age = age
        self.bounty = bounty

    def save_infor(self):
        file_exists = os.path.exists(CHARACTERS_FILE) and os.path.getsize(CHARACTERS_FILE) > 0
        with open(CHARACTERS_FILE, "a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=["Name", "Age", "Bounty"])
            if not file_exists:
                writer.writeheader()
            writer.writerow({
                "Name": self.name,
                "Age": self.age,
                "Bounty": self.bounty,
            })


class Crew:
    def __init__(self, crew_name, captain):
        self.crew_name = crew_name
        self.captain = captain
        self.members = []

    def save_infor(self):
        file_exists = os.path.exists(CREWS_FILE) and os.path.getsize(CREWS_FILE) > 0
        with open(CREWS_FILE, "a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=CREW_FIELDS)
            if not file_exists:
                writer.writeheader()
            writer.writerow({
                "Crew_name": self.crew_name,
                "Captain": self.captain,
                "Members": " | ".join(self.members),
            })


def load_characters():
    rows = []
    if os.path.exists(CHARACTERS_FILE) and os.path.getsize(CHARACTERS_FILE) > 0:
        with open(CHARACTERS_FILE, "r", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                rows.append(row)
    return rows


def load_crews():
    rows = []
    if os.path.exists(CREWS_FILE) and os.path.getsize(CREWS_FILE) > 0:
        with open(CREWS_FILE, "r", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                rows.append(row)
    return rows


def write_crews(rows):
    with open(CREWS_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=CREW_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def dashboard():
    data = [
        ["1. Create Pirate"],
        ["2. Create Crew"],
        ["3. Add Pirate to Crew"],
        ["4. Show Crew"],
        ["5. Show All Crews"],
        ["6. Find Highest Bounty"],
        ["7. Exit"],
    ]
    header = ["🏴‍☠️ ONE PIECE CREW MANAGER"]
    print(tabulate(data, headers=header, tablefmt="grid"))


def add_pirate():
    name = input("Name: ").lower().strip()
    if not name:
        print("Name cannot be empty.")
        return
    age = int(input("Age: "))
    bounty = int(input("Bounty: "))
    character = Pirate(name, age, bounty)
    character.save_infor()
    print(f"Saved {character.name.capitalize()} successfully")


def create_crew():
    crew_name = input("Crew Name: ").lower().strip()
    captain = input("Captain: ").lower().strip()
    characters = {row["Name"] for row in load_characters()}
    if captain not in characters:
        print(f"Captain '{captain}' not found in characters.csv")
        return
    if any(row["Crew_name"] == crew_name for row in load_crews()):
        print(f"Crew '{crew_name}' already exists.")
        return
    Crew(crew_name, captain).save_infor()
    print(f"Creating {crew_name.capitalize()} successfully and the captain is {captain.capitalize()}")


def add_pirate_to_crew():
    crew_name = input("Crew Name: ").lower().strip()
    pirate_name = input("Pirate Name: ").lower().strip()
    crews = load_crews()
    crew = next((row for row in crews if row["Crew_name"] == crew_name), None)
    if crew is None:
        print(f"Crew '{crew_name}' not found.")
        return
    if not any(row["Name"] == pirate_name for row in load_characters()):
        print(f"Pirate '{pirate_name}' not found in characters.csv")
        return
    members = [m.strip() for m in crew.get("Members", "").split("|") if m.strip()]
    if pirate_name in members:
        print(f"'{pirate_name}' is already in crew '{crew_name}'.")
        return
    members.append(pirate_name)
    crew["Members"] = " | ".join(members)
    write_crews(crews)
    print(f"Added {pirate_name.capitalize()} to {crew_name.capitalize()}")


def show_crew():
    crew_name = input("Crew Name: ").lower().strip()
    crew = next((row for row in load_crews() if row["Crew_name"] == crew_name), None)
    if crew is None:
        print(f"Crew '{crew_name}' not found.")
        return
    members = [m.strip() for m in crew.get("Members", "").split("|") if m.strip()]
    data = [
        ["Crew name", crew["Crew_name"].capitalize()],
        ["Captain", crew["Captain"].capitalize()],
        ["Members", ", ".join(m.capitalize() for m in members) if members else "None"],
    ]
    print(tabulate(data, tablefmt="grid"))


def show_all_crews():
    crews = load_crews()
    if not crews:
        print("No crews yet.")
        return
    data = [
        [
            c["Crew_name"].capitalize(),
            c["Captain"].capitalize(),
            len([m for m in c.get("Members", "").split("|") if m.strip()]),
        ]
        for c in crews
    ]
    print(tabulate(data, headers=["Crew name", "Captain", "Members"], tablefmt="grid"))


def find_highest_bounty():
    characters = [c for c in load_characters() if c.get("Bounty")]
    if not characters:
        print("No characters yet.")
        return
    highest = max(characters, key=lambda row: int(row["Bounty"]))
    data = [[highest["Name"].capitalize(), highest["Age"], highest["Bounty"]]]
    print(tabulate(data, headers=["Name", "Age", "Bounty"], tablefmt="grid"))


def main():
    while True:
        dashboard()
        try:
            choose_function = int(input("Choose: "))
        except ValueError:
            print("Please enter a valid number.")
            continue
        if choose_function == 1:
            add_pirate()
        elif choose_function == 2:
            create_crew()
        elif choose_function == 3:
            add_pirate_to_crew()
        elif choose_function == 4:
            show_crew()
        elif choose_function == 5:
            show_all_crews()
        elif choose_function == 6:
            find_highest_bounty()
        elif choose_function == 7:
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please choose 1 - 7.")
        print()


if __name__ == "__main__":
    main(

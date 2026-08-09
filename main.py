from tabulate import tabulate
import csv
import os
import sys
class Pirate:
    def __init__(self, name, age, bounty):
        self.name = name
        self.age = age
        self.bounty = bounty
    def save_infor(self):
        file_exists = os.path.exists("characters.csv") and os.path.getsize("characters.csv") > 0
        with open("characters.csv","a", newline = '',encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames = ['Name','Age','Bounty'])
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
    def save_infor(self):
        file_exists = os.path.exists("crews.csv") and os.path.getsize("crews.csv") > 0
        with open("crews.csv","a", newline = '',encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames = ['Crew_name', 'Captain'])
            if not file_exists:
                writer.writeheader()  
            writer.writerow({
                'Crew_name':self.crew_name,
                'Captain': self.captain
            })
def main():
    dashboard()
    choose_function = int(input("Choose: "))
    if choose_function == 1:
        add_pirate()
    elif choose_function == 2:
        try:
            print(create_crew())
        except ValueError:
            sys.exit("Not found")
def dashboard():
    data = [
        ["1. Create Pirate"],
        ["2. Create Crew"],
        ["3. Add Pirate to Crew"],
        ["4. Show Crew"],
        ["5. Show All Crews"],
        ["6. Find Highest Bounty"],
        ["7. Exit"]
    ]
    header = ["🏴‍☠️ ONE PIECE CREW MANAGER"]
    print(tabulate(data, headers = header, tablefmt="grid"))
def add_pirate():
    name = input("Name: ").lower().strip()
    age = int(input("Age: "))
    bounty = int(input("Bounty: "))
    character = Pirate(name, age, bounty)
    return f"Saved {character.name} successfully"
def create_crew():
    crew_name = input("Crew Name: ").lower().strip()
    captain = input("Captain: ").lower().strip()
    with open("characters.csv","r",encoding='utf-8') as file:
        reader = csv.DictReader(file)
        found = False
        for row in reader:
            if row["Name"] == captain:
                found = True
                break
        if found:
            crew = Crew(crew_name, captain)
            crew.save_infor()
            return f"Creating {crew_name.capitalize()} successfully and the captain is {captain.capitalize()}"
        else:
            raise ValueError
main()  
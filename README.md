# 🏴‍☠️ ONE PIECE CREW MANAGER

A command-line app built with Python OOP to manage One Piece pirates and their crews. Pirates and crews are stored in CSV files.

## Features

1. **Create Pirate** – add a new pirate with name, age, and bounty (saved to `characters.csv`)
2. **Create Crew** – create a crew with a captain (captain must already exist as a pirate)
3. **Add Pirate to Crew** – add an existing pirate as a member of an existing crew
4. **Show Crew** – view a single crew's name, captain, and members
5. **Show All Crews** – list every crew with its captain and member count
6. **Find Highest Bounty** – show the pirate with the highest bounty
7. **Exit** – quit the app

## Requirements

- Python 3
- [tabulate](https://pypi.org/project/tabulate/)

Install the dependency:

```bash
pip install tabulate
```

## Usage

```bash
python3 main.py
```

## Data Storage

| File           | Contents                                  |
| -------------- | ----------------------------------------- |
| `characters.csv` | `Name`, `Age`, `Bounty` for every pirate |
| `crews.csv`      | `Crew_name`, `Captain`, `Members` for every crew |

Members are stored as a pipe-separated (`|`) list inside the `Members` column.

## OOP Design

- `Pirate` – represents a pirate; `save_infor()` writes the pirate to `characters.csv`
- `Crew` – represents a crew; `save_infor()` writes the crew to `crews.csv`

# features/name_etymology.py

# Dictionary of sample name meanings
name_meanings = {
    "James": "Supplanter of fear, leader among stars.",
    "Nyota": "Star of hope and deep empathy.",
    "Spock": "Logic and strength in perfect harmony.",
    "Gabi": "Beacon of cosmic intuition and radiant brilliance.",
    "Sean": "Guardian of peace in all quadrants.",
    "Jean-Luc": "Resolute diplomat of stellar wisdom."
}

# List of Starfleet departments
departments = [
    "Command", "Science", "Medical", "Engineering",
    "Security", "Communications", "Navigation"
]

import random

def get_name_meaning(name):
    first_name = name.strip().split()[0]
    return name_meanings.get(first_name, "A name of unique power and mystery.")

def get_starfleet_assignment(name):
    first_letter = name.strip().upper()[0]
    department = departments[ord(first_letter) % len(departments)]
    return f"Assigned to {department} Division aboard the USS Ascendant."

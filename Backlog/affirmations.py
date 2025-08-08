import random

AFFIRMATIONS = [
    "You are grounded, calm, and strong.",
    "There is peace in the pause.",
    "Your energy is magnetic today.",
    "Breathe deep. You're on the right path.",
    "You’re built for beautiful, hard things."
    "You are enough just as you are.",
    "Your potential is limitless.",
    "You are capable of amazing things.",
    "You are worthy of love and respect.",
    "You have the power to create change.",
    "You are resilient and can overcome any challenge.",
    "You are deserving of happiness and success.",
    "You are a unique and valuable person.",
    "You are in control of your own destiny.",
    "You are surrounded by love and support.",
    "You are constantly growing and evolving.",
    "You are a source of inspiration to others.",
    "You are capable of achieving your dreams.",
    "You are a beacon of positivity and light.",
    "You are deserving of all the good things life has to offer.",
    "You are a work in progress, and that's okay.",
    "You are stronger than you think.",
    "You are capable of handling whatever comes your way.",
    "You are a beautiful person inside and out.",
    "You are making a difference in the world.",
    "You are loved more than you know.",
]

def get_random_affirmation():
    return random.choice(AFFIRMATIONS)

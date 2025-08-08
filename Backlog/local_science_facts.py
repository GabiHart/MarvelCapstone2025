
import random

science_facts = [
  "Neutron stars spin up to 600 times per second.",
  "Water can boil and freeze at once (triple point).",
  "The Sun contains 99.86% of our solar system's mass.",
  "Venus has a longer day than year.",
  "One spoonful of neutron star weighs a billion tons."
  "Jupiter's Great Red Spot is twice the size of Earth.",
  "String theory says particles vibrate like tiny strings.",
  "Your brain has 86 billion neurons firing signals every second.",
  "Time slows down at higher altitude — thanks to relativity.",
  "The universe is expanding, and galaxies are moving away from us.",
  "A day on Venus is longer than a year on Venus due to its slow rotation.",
  "The observable universe is about 93 billion light-years in diameter.",
  "Water can exist in three states: solid, liquid, and gas, depending on temperature and pressure.",
  "The human body contains about 60% water, essential for all life processes.",
  "DNA is made up of four nucleotides: adenine, thymine, cytosine, and guanine.",
  "The speed of sound is about 343 meters per second in air at room temperature.",
  "A black hole's gravity is so strong that nothing, not even light, can escape it.",
  "The Earth’s core is as hot as the surface of the sun, around 5,500 degrees Celsius.",
  "Photosynthesis converts sunlight into chemical energy in plants, producing oxygen as a byproduct.",
  "The human genome contains about 3 billion base pairs of DNA.",
  "The Milky Way galaxy is home to over 100 billion stars and is about 100,000 light-years in diameter.",
  "Atoms are made up of protons, neutrons, and electrons, with protons and neutrons forming the nucleus.",
  "The periodic table has 118 confirmed elements, each with unique properties.",
  "A light-year is the distance light travels in one year, about 9.46 trillion kilometers.",
  "The Earth's atmosphere is composed of 78% nitrogen, 21% oxygen, and trace amounts of other gases.",
  "The speed of light in a vacuum is approximately 299,792 kilometers per second.",
  "Quantum mechanics describes the behavior of particles at the smallest scales, where classical physics breaks down.",
  "The theory of evolution explains how species adapt and change over time through natural selection.",
]

planet_facts = [
    "Jupiter spins faster than any other planet.",
    "Mars has the solar system’s tallest volcano.",
    "Mercury swings from -170°C to 430°C daily.",
    "Saturn could float in water.",
    "Uranus spins sideways, causing extreme seasons."
]

def get_random_science_fact():
    return random.choice(science_facts)

def get_random_planet_fact():
    return random.choice(planet_facts)








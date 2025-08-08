import random
from datetime import datetime

def get_solar_flare_data():
    levels = ["None", "Minor", "Moderate", "Strong", "Severe"]
    return f"Solar Flare Level: {random.choice(levels)} — stay shielded, Agent."

def get_moon_phase():
    phases = [
        "New Moon", "Waxing Crescent", "First Quarter", "Waxing Gibbous",
        "Full Moon", "Waning Gibbous", "Last Quarter", "Waning Crescent"
    ]
    day_of_year = datetime.now().timetuple().tm_yday
    phase = phases[day_of_year % len(phases)]
    return f"Today's Moon Phase: {phase}"
                      
    
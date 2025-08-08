import random

zodiac_signs = [
    "Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
    "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"
]

zodiac_messages = {
    "Aries": "Today’s mission requires bold leadership.",
    "Taurus": "Stability in all systems brings clarity.",
    "Gemini": "Expect dual paths — choose wisely.",
    "Cancer": "Compassion is your cosmic weapon today.",
    "Leo": "Command presence detected. Lead with flair.",
    "Virgo": "Precision matters — align your instruments.",
    "Libra": "Balance your energy between diplomacy and action.",
    "Scorpio": "Intensity drives progress. Use it wisely.",
    "Sagittarius": "Explore new frontiers of thought.",
    "Capricorn": "Strategic planning yields victory.",
    "Aquarius": "Innovation fuels today’s warp drive.",
    "Pisces": "Intuition will steer your starship."
}

planetary_facts = [
    "Mars has the tallest volcano in the solar system — Olympus Mons.",
    "Venus spins backwards compared to most planets.",
    "Jupiter's moon Europa may harbor a subsurface ocean.",
    "Saturn’s rings are made mostly of ice and dust.",
    "Mercury has no atmosphere to retain heat — extreme temperature swings occur.",
    "Neptune has supersonic winds over 1,300 mph.",
    "Uranus rotates on its side with a 98-degree tilt."
]

def get_zodiac_forecast():
    sign = random.choice(zodiac_signs)
    message = zodiac_messages.get(sign, "The stars are quiet today.")
    return f"{sign} Forecast: {message}"

def get_planetary_fact():
    return random.choice(planetary_facts)

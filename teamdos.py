from meteostat import Point, Daily, Stations
from datetime import datetime
import pandas as pd
# Define date range (last 1 year)
end = datetime.now()
start = datetime(end.year - 1, end.month, end.day)
# Define location: Goshen, IN
location = Point(41.5823, -85.8344) #coordinates 
# Get daily weather data
data = Daily(location, start, end)
data = data.fetch()
# Add location name (static or from nearest station)
data['location'] = 'Milwaukee, WI'
# Reset index so 'time' becomes a column
data.reset_index(inplace=True)
# Optional: Rename or filter columns for clarity
output = data[['location', 'time', 'tavg', 'tmin', 'tmax', 'prcp']].rename(columns={
    'time': 'date',
    'tavg': 'avg_temp_C',
    'tmin': 'min_temp_C',
    'tmax': 'max_temp_C',
    'prcp': 'precip_mm'
})
# Save to CSV
output.to_csv('teamdos_weather_last_year.csv', index=False)
print(":white_check_mark: Weather data saved to teamdos_weather_last_year.csv")
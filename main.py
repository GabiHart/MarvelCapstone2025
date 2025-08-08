import customtkinter as ctk
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import requests
import json
import os
from datetime import datetime, timedelta
import threading
from PIL import Image, ImageTk, ImageDraw, ImageFilter
import io
import hashlib
import time
import webbrowser
from typing import Dict, List, Optional, Tuple
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch
import numpy as np
import pandas as pd
import csv

# Configure matplotlib for dark theme
plt.style.use('dark_background')

# Color schemes
MARVEL_COLORS = {
    'primary': '#E53E3E',      # Marvel Red
    'secondary': '#1A365D',    # Dark Blue
    'accent': '#FFD700',       # Gold
    'background': '#0F1419',   # Very Dark Blue
    'surface': '#1A202C',      # Dark Gray-Blue
    'text_primary': '#FFFFFF',
    'text_secondary': '#A0AEC0',
    'success': '#38A169',
    'warning': '#DD6B20',
    'error': '#E53E3E',
    'glass_blue': '#1B3A6B',   # Removed alpha channel
    'glass_overlay': '#000000' # For overlay effects
}

class ShieldGlassFrame(ctk.CTkFrame):
    """Enhanced glass effect frame with proper color handling"""
    
    def __init__(self, parent, blur_strength="medium", **kwargs):
        self.blur_strength = blur_strength
        
        # Fix color configuration - remove alpha channel and use solid colors
        glass_color = MARVEL_COLORS['glass_blue']  # Solid color without alpha
        
        super().__init__(
            parent,
            fg_color=glass_color,
            bg_color="transparent",
            corner_radius=15,
            **kwargs
        )
        
        self.setup_glass_effect()
    
    def setup_glass_effect(self):
        """Setup glass visual effects"""
        # Create border effect
        self.configure(border_width=1, border_color=MARVEL_COLORS['accent'])
        
    def _get_glass_color(self):
        """Get appropriate glass color without alpha issues"""
        return MARVEL_COLORS['glass_blue']

class MissionControlWidget(ShieldGlassFrame):
    """Advanced 7-day weather analysis with CSV upload and API integration"""
    
    def __init__(self, parent, weather_api: 'WeatherAPI'):
        super().__init__(parent, blur_strength="light")
        self.weather_api = weather_api
        self.csv_data = None
        self.api_data = {}
        self.setup_ui()
    
    def setup_ui(self):
        """Setup mission control UI"""
        self.grid_columnconfigure(0, weight=1)
        
        # Title
        title = MarvelLabel(self, text="🎯 MISSION CONTROL - 7 DAY WEATHER INTEL", font_type='marvel_large')
        title.grid(row=0, column=0, pady=(10, 20), sticky="ew")
        
        # Control Panel
        control_panel = ShieldGlassFrame(self, blur_strength="light")
        control_panel.grid(row=1, column=0, sticky="ew", padx=10, pady=5)
        control_panel.grid_columnconfigure((0, 1, 2), weight=1)
        
        # CSV Upload Section
        csv_frame = ctk.CTkFrame(control_panel, fg_color=MARVEL_COLORS['surface'])
        csv_frame.grid(row=0, column=0, sticky="ew", padx=5, pady=10)
        
        MarvelLabel(csv_frame, text="📁 CSV DATA", font_type='marvel_bold').grid(row=0, column=0, pady=5)
        
        upload_btn = MarvelButton(csv_frame, text="📂 UPLOAD CSV", command=self.upload_csv)
        upload_btn.grid(row=1, column=0, pady=5)
        
        self.csv_status = MarvelLabel(csv_frame, text="No CSV loaded", font_type='marvel')
        self.csv_status.grid(row=2, column=0, pady=5)
        
        # API Data Section
        api_frame = ctk.CTkFrame(control_panel, fg_color=MARVEL_COLORS['surface'])
        api_frame.grid(row=0, column=1, sticky="ew", padx=5, pady=10)
        
        MarvelLabel(api_frame, text="🌐 LIVE DATA", font_type='marvel_bold').grid(row=0, column=0, pady=5)
        
        self.city1_entry = MarvelEntry(api_frame, placeholder_text="City 1...")
        self.city1_entry.grid(row=1, column=0, pady=2, padx=5, sticky="ew")
        
        self.city2_entry = MarvelEntry(api_frame, placeholder_text="City 2...")
        self.city2_entry.grid(row=2, column=0, pady=2, padx=5, sticky="ew")
        
        fetch_btn = MarvelButton(api_frame, text="🔄 FETCH DATA", command=self.fetch_api_data)
        fetch_btn.grid(row=3, column=0, pady=5)
        
        # Analysis Section
        analysis_frame = ctk.CTkFrame(control_panel, fg_color=MARVEL_COLORS['surface'])
        analysis_frame.grid(row=0, column=2, sticky="ew", padx=5, pady=10)
        
        MarvelLabel(analysis_frame, text="📊 ANALYSIS", font_type='marvel_bold').grid(row=0, column=0, pady=5)
        
        generate_btn = MarvelButton(analysis_frame, text="📈 GENERATE CHART", command=self.generate_chart)
        generate_btn.grid(row=1, column=0, pady=5)
        
        legend_btn = MarvelButton(analysis_frame, text="🏷️ SHOW LEGEND", command=self.show_legend)
        legend_btn.grid(row=2, column=0, pady=5)
        
        export_btn = MarvelButton(analysis_frame, text="💾 EXPORT DATA", command=self.export_data)
        export_btn.grid(row=3, column=0, pady=5)
        
        # Chart Frame
        self.chart_frame = ctk.CTkFrame(self, fg_color=MARVEL_COLORS['surface'], height=500)
        self.chart_frame.grid(row=2, column=0, sticky="ew", padx=10, pady=10)
        self.chart_frame.grid_propagate(False)
        
        self.show_mission_placeholder()
    
    def show_mission_placeholder(self):
        """Show mission control placeholder"""
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        
        placeholder_frame = ctk.CTkFrame(self.chart_frame, fg_color="transparent")
        placeholder_frame.place(relx=0.5, rely=0.5, anchor="center")
        
        MarvelLabel(
            placeholder_frame,
            text="🎯 MISSION CONTROL READY",
            font_type='marvel_large',
            text_color=MARVEL_COLORS['accent']
        ).grid(row=0, column=0, pady=10)
        
        instructions = """
        OPERATIONAL STATUS: STANDBY
        
        📁 Upload CSV weather data for analysis
        🌐 Fetch live data from up to 2 cities
        📊 Generate comprehensive 7-day weather charts
        🏷️ View chart legend for data interpretation
        💾 Export combined analysis data
        
        READY FOR MISSION PARAMETERS...
        """
        
        MarvelLabel(
            placeholder_frame,
            text=instructions,
            font_type='marvel',
            justify="center"
        ).grid(row=1, column=0)
    
    def upload_csv(self):
        """Upload and process CSV weather data"""
        file_path = filedialog.askopenfilename(
            title="Select Weather CSV File",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if not file_path:
            return
        
        try:
            # Read CSV data
            self.csv_data = pd.read_csv(file_path)
            
            # Validate required columns
            required_columns = ['date', 'temperature']
            missing_columns = [col for col in required_columns if col not in self.csv_data.columns.str.lower()]
            
            if missing_columns:
                # Try common variations
                column_mapping = {
                    'date': ['date', 'day', 'time', 'datetime', 'timestamp'],
                    'temperature': ['temperature', 'temp', 'celsius', 'fahrenheit']
                }
                
                for req_col, variations in column_mapping.items():
                    for var in variations:
                        if var in self.csv_data.columns.str.lower():
                            self.csv_data.rename(columns={
                                self.csv_data.columns[self.csv_data.columns.str.lower() == var][0]: req_col
                            }, inplace=True)
                            break
            
            # Check again after mapping
            if 'date' not in self.csv_data.columns or 'temperature' not in self.csv_data.columns:
                messagebox.showerror("CSV Error", 
                    "CSV must contain 'date' and 'temperature' columns.\n" +
                    f"Found columns: {', '.join(self.csv_data.columns)}")
                return
            
            # Process dates
            try:
                self.csv_data['date'] = pd.to_datetime(self.csv_data['date'])
            except:
                messagebox.showerror("Date Error", "Unable to parse dates in CSV file.")
                return
            
            # Sort by date
            self.csv_data = self.csv_data.sort_values('date')
            
            # Update status
            self.csv_status.configure(
                text=f"✅ CSV loaded: {len(self.csv_data)} records",
                text_color=MARVEL_COLORS['success']
            )
            
            messagebox.showinfo("CSV Upload", f"Successfully loaded {len(self.csv_data)} weather records!")
            
        except Exception as e:
            messagebox.showerror("CSV Error", f"Failed to load CSV file:\n{str(e)}")
            self.csv_status.configure(
                text="❌ CSV load failed",
                text_color=MARVEL_COLORS['error']
            )
    
    def fetch_api_data(self):
        """Fetch 7-day forecast data from API"""
        city1 = self.city1_entry.get().strip()
        city2 = self.city2_entry.get().strip()
        
        if not city1 and not city2:
            messagebox.showwarning("Input Required", "Please enter at least one city name!")
            return
        
        if not self.weather_api:
            messagebox.showerror("API Error", "Weather API not configured!")
            return
        
        # Show loading
        self.show_loading_mission("Fetching weather intelligence...")
        
        def fetch_data():
            try:
                self.api_data = {}
                
                for city in [city1, city2]:
                    if city:
                        try:
                            # Get 7-day forecast (OpenWeatherMap provides 5 days, we'll extend with current + forecast)
                            current = self.weather_api.get_current_weather(city)
                            forecast = self.weather_api.get_forecast(city, days=5)
                            
                            # Process forecast data
                            dates = []
                            temps = []
                            
                            # Add current weather
                            dates.append(datetime.now())
                            temps.append(current['main']['temp'])
                            
                            # Add forecast data (take one per day)
                            seen_dates = set()
                            for item in forecast['list']:
                                dt = datetime.fromtimestamp(item['dt'])
                                date_key = dt.strftime('%Y-%m-%d')
                                
                                if date_key not in seen_dates and len(dates) < 7:
                                    dates.append(dt)
                                    temps.append(item['main']['temp'])
                                    seen_dates.add(date_key)
                            
                            self.api_data[city] = {
                                'dates': dates,
                                'temperatures': temps,
                                'city_info': current
                            }
                            
                        except Exception as e:
                            print(f"Error fetching data for {city}: {e}")
                            continue
                
                self.root.after(0, lambda: self.on_api_data_loaded())
                
            except Exception as e:
                self.root.after(0, lambda: self.show_api_error(f"API fetch failed: {str(e)}"))
        
        threading.Thread(target=fetch_data, daemon=True).start()
    
    def on_api_data_loaded(self):
        """Handle API data loading completion"""
        if self.api_data:
            cities = list(self.api_data.keys())
            message = f"✅ Live data loaded for: {', '.join(cities)}"
            messagebox.showinfo("API Data", f"Successfully loaded 7-day forecasts for {len(cities)} cities!")
        else:
            message = "❌ No API data loaded"
            messagebox.showerror("API Error", "Failed to load data for any cities!")
        
        self.show_mission_placeholder()
    
    def show_loading_mission(self, message):
        """Show loading message for mission control"""
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        
        loading_label = MarvelLabel(
            self.chart_frame,
            text=f"⚡ {message}",
            font_type='marvel_large'
        )
        loading_label.place(relx=0.5, rely=0.5, anchor="center")
    
    def show_api_error(self, error_msg):
        """Show API error"""
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        
        error_label = MarvelLabel(
            self.chart_frame,
            text=f"❌ {error_msg}",
            text_color=MARVEL_COLORS['error'],
            font_type='marvel'
        )
        error_label.place(relx=0.5, rely=0.5, anchor="center")
    
    def generate_chart(self):
        """Generate comprehensive 7-day weather chart"""
        if not self.csv_data and not self.api_data:
            messagebox.showwarning("No Data", "Please load CSV data or fetch API data first!")
            return
        
        self.show_loading_mission("Generating advanced weather analysis...")
        
        def create_chart():
            try:
                # Create figure with Marvel styling
                fig, ax = plt.subplots(figsize=(12, 8), facecolor=MARVEL_COLORS['background'])
                ax.set_facecolor(MARVEL_COLORS['surface'])
                
                # Plot CSV data if available
                if self.csv_data is not None:
                    csv_dates = self.csv_data['date'].dt.strftime('%m/%d')
                    csv_temps = self.csv_data['temperature']
                    
                    ax.plot(csv_dates, csv_temps, 
                           color='#ccff99', linewidth=3, marker='s', markersize=8,
                           label='🟩 CSV Temperature', alpha=0.8)
                
                # Plot API data if available
                colors = ['#3399ff', '#ff9933']  # Blue for city 1, Orange for city 2
                markers = ['o', '^']
                
                for i, (city, data) in enumerate(self.api_data.items()):
                    if i < 2:  # Limit to 2 cities
                        dates_formatted = [d.strftime('%m/%d') for d in data['dates']]
                        
                        symbol = '🟦' if i == 0 else '🟧'
                        ax.plot(dates_formatted, data['temperatures'],
                               color=colors[i], linewidth=3, marker=markers[i], markersize=8,
                               label=f'{symbol} {city} Temperature', alpha=0.9)
                
                # Styling
                ax.set_title('7-DAY WEATHER INTELLIGENCE REPORT', 
                           color=MARVEL_COLORS['text_primary'], fontsize=16, fontweight='bold', pad=20)
                ax.set_xlabel('Date', color=MARVEL_COLORS['text_primary'], fontsize=12)
                ax.set_ylabel('Temperature (°C)', color=MARVEL_COLORS['text_primary'], fontsize=12)
                
                # Grid and styling
                ax.grid(True, alpha=0.3, color=MARVEL_COLORS['text_secondary'])
                ax.tick_params(colors=MARVEL_COLORS['text_secondary'], rotation=45)
                
                # Legend
                legend = ax.legend(loc='upper right', fancybox=True, shadow=True)
                legend.get_frame().set_facecolor(MARVEL_COLORS['surface'])
                legend.get_frame().set_alpha(0.9)
                
                for text in legend.get_texts():
                    text.set_color(MARVEL_COLORS['text_primary'])
                
                # Style spines
                for spine in ax.spines.values():
                    spine.set_color(MARVEL_COLORS['text_secondary'])
                
                # Add temperature alerts (red zones for extreme temps)
                if self.csv_data is not None:
                    high_temps = self.csv_data[self.csv_data['temperature'] > 35]
                    if not high_temps.empty:
                        for _, row in high_temps.iterrows():
                            ax.axhline(y=row['temperature'], color='#990000', alpha=0.3, linewidth=2)
                
                plt.tight_layout()
                
                # Display chart
                self.root.after(0, lambda: self.display_mission_chart(fig))
                
            except Exception as e:
                self.root.after(0, lambda: self.show_api_error(f"Chart generation failed: {str(e)}"))
        
        threading.Thread(target=create_chart, daemon=True).start()
    
    def display_mission_chart(self, fig):
        """Display the generated chart"""
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        
        canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
    
    def show_legend(self):
        """Show chart legend window"""
        legend_window = ctk.CTkToplevel(self.root)
        legend_window.title("Chart Icon Legend")
        legend_window.geometry("400x300")
        legend_window.configure(fg_color=MARVEL_COLORS['background'])
        
        # Make window stay on top
        legend_window.transient(self.root)
        legend_window.grab_set()
        
        MarvelLabel(legend_window, text="Chart Icon Legend", font_type='marvel_large').pack(pady=20)
        
        legend_items = [
            ("🟦  City 1 Temperature", MARVEL_COLORS['primary']),
            ("🟧  City 2 Temperature", "#ff9933"),
            ("🟩  CSV Temperature", "#ccff99"),
            ("🔴  Temperature Alert Zone", MARVEL_COLORS['error'])
        ]
        
        for text, color in legend_items:
            label = MarvelLabel(legend_window, text=text, font_type='marvel_bold')
            label.configure(text_color=color)
            label.pack(pady=5)
        
        # Instructions
        instructions = """
        LEGEND GUIDE:
        • Blue line: Live API data from first city
        • Orange line: Live API data from second city  
        • Green line: Historical CSV data
        • Red zones: Temperature alerts (>35°C)
        
        Data points show daily temperature readings
        over 7-day analysis period.
        """
        
        MarvelLabel(legend_window, text=instructions, font_type='marvel', justify="left").pack(pady=20)
        
        close_btn = MarvelButton(legend_window, text="CLOSE", command=legend_window.destroy)
        close_btn.pack(pady=10)
    
    def export_data(self):
        """Export combined data analysis"""
        if not self.csv_data and not self.api_data:
            messagebox.showwarning("No Data", "No data available to export!")
            return
        
        file_path = filedialog.asksaveasfilename(
            title="Export Weather Analysis",
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if not file_path:
            return
        
        try:
            export_data = []
            
            # Add CSV data if available
            if self.csv_data is not None:
                for _, row in self.csv_data.iterrows():
                    export_data.append({
                        'Date': row['date'].strftime('%Y-%m-%d'),
                        'Source': 'CSV',
                        'City': 'CSV_Data',
                        'Temperature': row['temperature']
                    })
            
            # Add API data if available
            for city, data in self.api_data.items():
                for date, temp in zip(data['dates'], data['temperatures']):
                    export_data.append({
                        'Date': date.strftime('%Y-%m-%d'),
                        'Source': 'API',
                        'City': city,
                        'Temperature': temp
                    })
            
            # Create DataFrame and save
            export_df = pd.DataFrame(export_data)
            export_df.to_csv(file_path, index=False)
            
            messagebox.showinfo("Export Complete", f"Data exported to {file_path}")
            
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export data:\n{str(e)}")

class MCUTimelineWidget(ShieldGlassFrame):
    """MCU Movie Timeline Widget"""
    
    def __init__(self, parent):
        super().__init__(parent, blur_strength="light")
        self.setup_ui()
    
    def setup_ui(self):
        """Setup MCU timeline UI"""
        self.grid_columnconfigure(0, weight=1)
        
        # Title
        title = MarvelLabel(self, text="🎬 MCU MOVIE TIMELINE", font_type='marvel_large')
        title.grid(row=0, column=0, pady=(10, 20), sticky="ew")
        
        # Timeline scrollable frame
        self.timeline_frame = ctk.CTkScrollableFrame(
            self,
            fg_color=MARVEL_COLORS['surface'],
            height=600
        )
        self.timeline_frame.grid(row=1, column=0, sticky="ew", padx=10, pady=10)
        self.timeline_frame.grid_columnconfigure(0, weight=1)
        
        self.create_timeline()
    
    def create_timeline(self):
        """Create MCU timeline with phases"""
        
        # MCU movie data organized by phases
        mcu_phases = {
            "Phase One: The Infinity Saga Begins": [
                {"title": "Iron Man", "year": 2008, "description": "Tony Stark becomes Iron Man", "color": MARVEL_COLORS['primary']},
                {"title": "The Incredible Hulk", "year": 2008, "description": "Bruce Banner and the Hulk", "color": "#90EE90"},
                {"title": "Iron Man 2", "year": 2010, "description": "Return of Tony Stark", "color": MARVEL_COLORS['primary']},
                {"title": "Thor", "year": 2011, "description": "God of Thunder arrives", "color": "#FFD700"},
                {"title": "Captain America: The First Avenger", "year": 2011, "description": "The Star-Spangled Man", "color": "#4169E1"},
                {"title": "The Avengers", "year": 2012, "description": "Earth's Mightiest Heroes assemble", "color": MARVEL_COLORS['accent']}
            ],
            "Phase Two: Expanding the Universe": [
                {"title": "Iron Man 3", "year": 2013, "description": "Tony faces the Mandarin", "color": MARVEL_COLORS['primary']},
                {"title": "Thor: The Dark World", "year": 2013, "description": "Defending the Nine Realms", "color": "#FFD700"},
                {"title": "Captain America: The Winter Soldier", "year": 2014, "description": "HYDRA's return", "color": "#4169E1"},
                {"title": "Guardians of the Galaxy", "year": 2014, "description": "Space adventure begins", "color": "#9370DB"},
                {"title": "Avengers: Age of Ultron", "year": 2015, "description": "The Age of Ultron", "color": MARVEL_COLORS['error']},
                {"title": "Ant-Man", "year": 2015, "description": "Go big by going small", "color": "#FF6347"}
            ],
            "Phase Three: The Infinity Saga Conclusion": [
                {"title": "Captain America: Civil War", "year": 2016, "description": "Heroes divided", "color": "#4169E1"},
                {"title": "Doctor Strange", "year": 2016, "description": "Master of the Mystic Arts", "color": "#20B2AA"},
                {"title": "Guardians of the Galaxy Vol. 2", "year": 2017, "description": "Family reunion", "color": "#9370DB"},
                {"title": "Spider-Man: Homecoming", "year": 2017, "description": "Your friendly neighborhood Spider-Man", "color": "#DC143C"},
                {"title": "Thor: Ragnarok", "year": 2017, "description": "Twilight of the Gods", "color": "#FFD700"},
                {"title": "Black Panther", "year": 2018, "description": "King of Wakanda", "color": "#8A2BE2"},
                {"title": "Avengers: Infinity War", "year": 2018, "description": "The Titan's quest begins", "color": "#800080"},
                {"title": "Ant-Man and the Wasp", "year": 2018, "description": "Partners in crime-fighting", "color": "#FF6347"},
                {"title": "Captain Marvel", "year": 2019, "description": "Higher, further, faster", "color": "#FFB6C1"},
                {"title": "Avengers: Endgame", "year": 2019, "description": "The ultimate sacrifice", "color": MARVEL_COLORS['accent']},
                {"title": "Spider-Man: Far From Home", "year": 2019, "description": "European vacation gone wrong", "color": "#DC143C"}
            ],
            "Phase Four: Multiverse Saga": [
                {"title": "Black Widow", "year": 2021, "description": "Natasha's final mission", "color": "#000000"},
                {"title": "Shang-Chi and the Legend of the Ten Rings", "year": 2021, "description": "Master of Kung Fu", "color": "#DAA520"},
                {"title": "Eternals", "year": 2021, "description": "Ancient cosmic beings", "color": "#4682B4"},
                {"title": "Spider-Man: No Way Home", "year": 2021, "description": "Multiverse unleashed", "color": "#DC143C"},
                {"title": "Doctor Strange in the Multiverse of Madness", "year": 2022, "description": "Reality is not what it seems", "color": "#20B2AA"},
                {"title": "Thor: Love and Thunder", "year": 2022, "description": "The God of Thunder returns", "color": "#FFD700"},
                {"title": "Black Panther: Wakanda Forever", "year": 2022, "description": "Honoring a legacy", "color": "#8A2BE2"}
            ],
            "Phase Five & Beyond": [
                {"title": "Ant-Man and the Wasp: Quantumania", "year": 2023, "description": "Quantum realm adventure", "color": "#FF6347"},
                {"title": "Guardians of the Galaxy Vol. 3", "year": 2023, "description": "The final chapter", "color": "#9370DB"},
                {"title": "The Marvels", "year": 2023, "description": "Three heroes, one destiny", "color": "#FFB6C1"},
                {"title": "Upcoming Movies", "year": 2024, "description": "The adventure continues...", "color": MARVEL_COLORS['accent']}
            ]
        }
        
        row = 0
        
        for phase, movies in mcu_phases.items():
            # Phase header
            phase_header = ctk.CTkFrame(self.timeline_frame, fg_color=MARVEL_COLORS['primary'], height=50)
            phase_header.grid(row=row, column=0, sticky="ew", padx=10, pady=(20, 10))
            phase_header.grid_propagate(False)
            
            phase_label = MarvelLabel(phase_header, text=phase, font_type='marvel_bold')
            phase_label.place(relx=0.5, rely=0.5, anchor="center")
            
            row += 1
            
            # Movies in phase
            for movie in movies:
                movie_frame = ctk.CTkFrame(self.timeline_frame, fg_color=MARVEL_COLORS['background'])
                movie_frame.grid(row=row, column=0, sticky="ew", padx=20, pady=5)
                movie_frame.grid_columnconfigure(1, weight=1)
                
                # Year badge
                year_frame = ctk.CTkFrame(movie_frame, fg_color=movie['color'], width=60)
                year_frame.grid(row=0, column=0, rowspan=2, padx=10, pady=10, sticky="ns")
                year_frame.grid_propagate(False)
                
                year_label = MarvelLabel(year_frame, text=str(movie['year']), font_type='marvel_bold')
                year_label.place(relx=0.5, rely=0.5, anchor="center")
                
                # Movie title
                title_label = MarvelLabel(movie_frame, text=movie['title'], font_type='marvel_bold')
                title_label.grid(row=0, column=1, sticky="w", padx=10, pady=(10, 0))
                
                # Description
                desc_label = MarvelLabel(
                    movie_frame, 
                    text=movie['description'], 
                    font_type='marvel',
                    text_color=MARVEL_COLORS['text_secondary']
                )
                desc_label.grid(row=1, column=1, sticky="w", padx=10, pady=(0, 10))
                
                row += 1
        
        # Timeline stats
        stats_frame = ShieldGlassFrame(self.timeline_frame, blur_strength="light")
        stats_frame.grid(row=row, column=0, sticky="ew", padx=10, pady=20)
        
        MarvelLabel(stats_frame, text="📊 MCU STATISTICS", font_type='marvel_bold').grid(row=0, column=0, pady=10)
        
        total_movies = sum(len(movies) for movies in mcu_phases.values()) - 1  # Subtract "upcoming"
        stats_text = f"""
        Total Released Movies: {total_movies}
        Phases Completed: 3
        Years of MCU: 2008 - Present
        Box Office: $28+ Billion Worldwide
        
        The Marvel Cinematic Universe continues to expand
        with new heroes, stories, and adventures!
        """
        
        MarvelLabel(stats_frame, text=stats_text, font_type='marvel', justify="left").grid(row=1, column=0, padx=10, pady=(0, 10))
        import customtkinter as ctk
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import requests
import json
import os
from datetime import datetime, timedelta
import threading
from PIL import Image, ImageTk, ImageDraw, ImageFilter
import io
import hashlib
import time
import webbrowser
from typing import Dict, List, Optional, Tuple
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch
import numpy as np
import pandas as pd
import csv

# Configure matplotlib for dark theme
plt.style.use('dark_background')

# Color schemes
MARVEL_COLORS = {
    'primary': '#E53E3E',      # Marvel Red
    'secondary': '#1A365D',    # Dark Blue
    'accent': '#FFD700',       # Gold
    'background': '#0F1419',   # Very Dark Blue
    'surface': '#1A202C',      # Dark Gray-Blue
    'text_primary': '#FFFFFF',
    'text_secondary': '#A0AEC0',
    'success': '#38A169',
    'warning': '#DD6B20',
    'error': '#E53E3E',
    'glass_blue': '#1B3A6B',   # Removed alpha channel
    'glass_overlay': '#000000' # For overlay effects
}

class FontManager:
    """Manages font loading and fallback"""
    
    def __init__(self):
        self.fonts = {}
        self.load_fonts()
    
    def load_fonts(self):
        """Load custom fonts with fallbacks"""
        try:
            # Try to load Marvel font
            marvel_font_path = "Marvel-Regular.ttf"
            if os.path.exists(marvel_font_path):
                # Register the font
                import tkinter.font as tkfont
                self.fonts['marvel'] = tkfont.Font(family="Marvel", size=12)
                self.fonts['marvel_bold'] = tkfont.Font(family="Marvel", size=12, weight="bold")
                self.fonts['marvel_large'] = tkfont.Font(family="Marvel", size=16, weight="bold")
                self.fonts['marvel_xl'] = tkfont.Font(family="Marvel", size=20, weight="bold")
                print("Marvel font loaded successfully!")
            else:
                raise FileNotFoundError("Marvel font not found")
        except Exception as e:
            print(f"Could not load Marvel font: {e}")
            # Fallback fonts
            import tkinter.font as tkfont
            self.fonts['marvel'] = tkfont.Font(family="Helvetica", size=12)
            self.fonts['marvel_bold'] = tkfont.Font(family="Helvetica", size=12, weight="bold")
            self.fonts['marvel_large'] = tkfont.Font(family="Helvetica", size=16, weight="bold")
            self.fonts['marvel_xl'] = tkfont.Font(family="Helvetica", size=20, weight="bold")
    
    def get_font(self, font_type='marvel'):
        """Get font with fallback"""
        return self.fonts.get(font_type, self.fonts['marvel'])

# Global font manager
font_manager = FontManager()

class ShieldGlassFrame(ctk.CTkFrame):
    """Enhanced glass effect frame with proper color handling"""
    
    def __init__(self, parent, blur_strength="medium", **kwargs):
        self.blur_strength = blur_strength
        
        # Fix color configuration - remove alpha channel and use solid colors
        glass_color = MARVEL_COLORS['glass_blue']  # Solid color without alpha
        
        super().__init__(
            parent,
            fg_color=glass_color,
            bg_color="transparent",
            corner_radius=15,
            **kwargs
        )
        
        self.setup_glass_effect()
    
    def setup_glass_effect(self):
        """Setup glass visual effects"""
        # Create border effect
        self.configure(border_width=1, border_color=MARVEL_COLORS['accent'])
        
    def _get_glass_color(self):
        """Get appropriate glass color without alpha issues"""
        return MARVEL_COLORS['glass_blue']

class MarvelButton(ctk.CTkButton):
    """Custom Marvel-themed button"""
    
    def __init__(self, parent, text="", **kwargs):
        # Set Marvel styling
        button_kwargs = {
            'fg_color': MARVEL_COLORS['primary'],
            'hover_color': '#C53030',  # Darker red on hover
            'text_color': MARVEL_COLORS['text_primary'],
            'font': font_manager.get_font('marvel_bold'),
            'corner_radius': 10,
            'border_width': 2,
            'border_color': MARVEL_COLORS['accent'],
            **kwargs
        }
        
        super().__init__(parent, text=text, **button_kwargs)

class MarvelEntry(ctk.CTkEntry):
    """Custom Marvel-themed entry widget"""
    
    def __init__(self, parent, **kwargs):
        entry_kwargs = {
            'fg_color': MARVEL_COLORS['surface'],
            'text_color': MARVEL_COLORS['text_primary'],
            'placeholder_text_color': MARVEL_COLORS['text_secondary'],
            'border_color': MARVEL_COLORS['accent'],
            'font': font_manager.get_font('marvel'),
            **kwargs
        }
        
        super().__init__(parent, **entry_kwargs)

class MarvelLabel(ctk.CTkLabel):
    """Custom Marvel-themed label"""
    
    def __init__(self, parent, text="", font_type='marvel', **kwargs):
        label_kwargs = {
            'text_color': MARVEL_COLORS['text_primary'],
            'font': font_manager.get_font(font_type),
            'bg_color': 'transparent',
            **kwargs
        }
        
        super().__init__(parent, text=text, **label_kwargs)

class WeatherAPI:
    """Weather API handler with improved error handling"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "http://api.openweathermap.org/data/2.5"
        self.cache = {}
        self.cache_duration = 300  # 5 minutes
    
    def _get_cache_key(self, endpoint: str, params: dict) -> str:
        """Generate cache key"""
        param_str = "&".join([f"{k}={v}" for k, v in sorted(params.items())])
        return hashlib.md5(f"{endpoint}?{param_str}".encode()).hexdigest()
    
    def _is_cache_valid(self, cache_entry: dict) -> bool:
        """Check if cache entry is still valid"""
        return time.time() - cache_entry['timestamp'] < self.cache_duration
    
    def _make_request(self, endpoint: str, params: dict) -> dict:
        """Make API request with caching"""
        cache_key = self._get_cache_key(endpoint, params)
        
        # Check cache first
        if cache_key in self.cache and self._is_cache_valid(self.cache[cache_key]):
            return self.cache[cache_key]['data']
        
        # Add API key to params
        params['appid'] = self.api_key
        
        try:
            response = requests.get(f"{self.base_url}/{endpoint}", params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            # Cache the response
            self.cache[cache_key] = {
                'data': data,
                'timestamp': time.time()
            }
            
            return data
            
        except requests.exceptions.RequestException as e:
            raise Exception(f"Weather API request failed: {str(e)}")
        except json.JSONDecodeError as e:
            raise Exception(f"Invalid JSON response: {str(e)}")
    
    def get_current_weather(self, city: str) -> dict:
        """Get current weather for a city"""
        params = {'q': city, 'units': 'metric'}
        return self._make_request('weather', params)
    
    def get_forecast(self, city: str, days: int = 5) -> dict:
        """Get weather forecast"""
        params = {'q': city, 'units': 'metric', 'cnt': days * 8}  # 8 forecasts per day (3-hour intervals)
        return self._make_request('forecast', params)
    
    def compare_cities(self, cities: List[str]) -> List[dict]:
        """Compare weather across multiple cities"""
        results = []
        for city in cities:
            try:
                weather_data = self.get_current_weather(city.strip())
                results.append({
                    'city': city.strip(),
                    'data': weather_data,
                    'error': None
                })
            except Exception as e:
                results.append({
                    'city': city.strip(),
                    'data': None,
                    'error': str(e)
                })
        return results

class MarvelAPI:
    """Marvel Comics API handler"""
    
    def __init__(self, public_key: str, private_key: str):
        self.public_key = public_key
        self.private_key = private_key
        self.base_url = "https://gateway.marvel.com/v1/public"
        self.cache = {}
        self.cache_duration = 3600  # 1 hour
    
    def _generate_hash(self, timestamp: str) -> str:
        """Generate required hash for Marvel API"""
        return hashlib.md5(f"{timestamp}{self.private_key}{self.public_key}".encode()).hexdigest()
    
    def _get_auth_params(self) -> dict:
        """Get authentication parameters"""
        timestamp = str(int(time.time()))
        return {
            'ts': timestamp,
            'apikey': self.public_key,
            'hash': self._generate_hash(timestamp)
        }
    
    def _make_request(self, endpoint: str, params: dict = None) -> dict:
        """Make authenticated request to Marvel API"""
        if params is None:
            params = {}
        
        # Add authentication
        auth_params = self._get_auth_params()
        params.update(auth_params)
        
        cache_key = hashlib.md5(f"{endpoint}?{json.dumps(params, sort_keys=True)}".encode()).hexdigest()
        
        # Check cache
        if cache_key in self.cache and time.time() - self.cache[cache_key]['timestamp'] < self.cache_duration:
            return self.cache[cache_key]['data']
        
        try:
            response = requests.get(f"{self.base_url}/{endpoint}", params=params, timeout=15)
            response.raise_for_status()
            
            data = response.json()
            
            # Cache response
            self.cache[cache_key] = {
                'data': data,
                'timestamp': time.time()
            }
            
            return data
            
        except requests.exceptions.RequestException as e:
            raise Exception(f"Marvel API request failed: {str(e)}")
    
    def search_characters(self, query: str, limit: int = 20) -> dict:
        """Search for Marvel characters"""
        params = {
            'nameStartsWith': query,
            'limit': limit,
            'orderBy': 'name'
        }
        return self._make_request('characters', params)
    
    def get_character_comics(self, character_id: int, limit: int = 10) -> dict:
        """Get comics for a character"""
        params = {'limit': limit, 'orderBy': '-modified'}
        return self._make_request(f'characters/{character_id}/comics', params)
    
    def search_comics(self, query: str = None, limit: int = 20) -> dict:
        """Search for comics"""
        params = {'limit': limit, 'orderBy': '-modified'}
        if query:
            params['titleStartsWith'] = query
        return self._make_request('comics', params)

class WeatherWidget(ShieldGlassFrame):
    """Enhanced weather widget with comparison features"""
    
    def __init__(self, parent, weather_api: WeatherAPI):
        super().__init__(parent, blur_strength="light")
        self.weather_api = weather_api
        self.current_city = None
        self.setup_ui()
    
    def setup_ui(self):
        """Setup weather widget UI"""
        self.grid_columnconfigure(0, weight=1)
        
        # Title
        title = MarvelLabel(self, text="🌤️ WEATHER COMMAND CENTER", font_type='marvel_large')
        title.grid(row=0, column=0, pady=(10, 20), sticky="ew")
        
        # City input frame
        input_frame = ctk.CTkFrame(self, fg_color="transparent")
        input_frame.grid(row=1, column=0, sticky="ew", padx=10, pady=5)
        input_frame.grid_columnconfigure(0, weight=1)
        
        self.city_entry = MarvelEntry(input_frame, placeholder_text="Enter city name...")
        self.city_entry.grid(row=0, column=0, sticky="ew", padx=(0, 10))
        self.city_entry.bind("<Return>", lambda e: self.get_weather())
        
        search_btn = MarvelButton(input_frame, text="🔍 GET WEATHER", command=self.get_weather)
        search_btn.grid(row=0, column=1)
        
        # Weather display frame
        self.weather_display = ctk.CTkFrame(self, fg_color=MARVEL_COLORS['surface'])
        self.weather_display.grid(row=2, column=0, sticky="ew", padx=10, pady=10)
        self.weather_display.grid_columnconfigure(0, weight=1)
        
        # Initially show placeholder
        self.show_placeholder()
        
        # Comparison frame
        self.setup_comparison_ui()
    
    def setup_comparison_ui(self):
        """Setup city comparison UI"""
        compare_frame = ShieldGlassFrame(self, blur_strength="light")
        compare_frame.grid(row=3, column=0, sticky="ew", padx=10, pady=10)
        compare_frame.grid_columnconfigure(0, weight=1)
        
        MarvelLabel(compare_frame, text="🏙️ CITY COMPARISON", font_type='marvel_bold').grid(row=0, column=0, pady=10)
        
        # Cities input
        cities_frame = ctk.CTkFrame(compare_frame, fg_color="transparent")
        cities_frame.grid(row=1, column=0, sticky="ew", padx=10, pady=5)
        cities_frame.grid_columnconfigure(0, weight=1)
        
        self.cities_entry = MarvelEntry(
            cities_frame, 
            placeholder_text="Enter cities separated by commas (e.g., New York, London, Tokyo)"
        )
        self.cities_entry.grid(row=0, column=0, sticky="ew", padx=(0, 10))
        self.cities_entry.bind("<Return>", lambda e: self.compare_cities())
        
        compare_btn = MarvelButton(cities_frame, text="⚖️ COMPARE", command=self.compare_cities)
        compare_btn.grid(row=0, column=1)
        
        # Comparison results frame
        self.comparison_frame = ctk.CTkFrame(compare_frame, fg_color=MARVEL_COLORS['background'])
        self.comparison_frame.grid(row=2, column=0, sticky="ew", padx=10, pady=10)
    
    def show_placeholder(self):
        """Show placeholder content"""
        for widget in self.weather_display.winfo_children():
            widget.destroy()
        
        placeholder = MarvelLabel(
            self.weather_display,
            text="🦸‍♂️ Enter a city name above to get weather intelligence!",
            font_type='marvel'
        )
        placeholder.grid(row=0, column=0, pady=20)
    
    def get_weather(self):
        """Get weather for entered city"""
        city = self.city_entry.get().strip()
        if not city:
            messagebox.showwarning("Input Required", "Please enter a city name!")
            return
        
        # Show loading
        self.show_loading("Getting weather intel...")
        
        # Get weather in thread
        def fetch_weather():
            try:
                weather_data = self.weather_api.get_current_weather(city)
                self.root.after(0, lambda: self.display_weather(weather_data))
            except Exception as e:
                self.root.after(0, lambda: self.show_error(f"Failed to get weather: {str(e)}"))
        
        threading.Thread(target=fetch_weather, daemon=True).start()
    
    def show_loading(self, message="Loading..."):
        """Show loading message"""
        for widget in self.weather_display.winfo_children():
            widget.destroy()
        
        loading_label = MarvelLabel(self.weather_display, text=f"⚡ {message}", font_type='marvel')
        loading_label.grid(row=0, column=0, pady=20)
    
    def display_weather(self, data):
        """Display weather data"""
        for widget in self.weather_display.winfo_children():
            widget.destroy()
        
        self.weather_display.grid_columnconfigure((0, 1, 2), weight=1)
        
        # City name and country
        city_label = MarvelLabel(
            self.weather_display,
            text=f"📍 {data['name']}, {data['sys']['country']}",
            font_type='marvel_large'
        )
        city_label.grid(row=0, column=0, columnspan=3, pady=(10, 5))
        
        # Temperature (big display)
        temp_frame = ctk.CTkFrame(self.weather_display, fg_color=MARVEL_COLORS['primary'])
        temp_frame.grid(row=1, column=0, columnspan=3, pady=10, padx=10, sticky="ew")
        
        temp_label = MarvelLabel(
            temp_frame,
            text=f"{int(data['main']['temp'])}°C",
            font_type='marvel_xl'
        )
        temp_label.grid(row=0, column=0, pady=10)
        
        # Weather description
        desc_label = MarvelLabel(
            self.weather_display,
            text=data['weather'][0]['description'].title(),
            font_type='marvel_bold'
        )
        desc_label.grid(row=2, column=0, columnspan=3, pady=5)
        
        # Weather details grid
        details = [
            ("Feels Like", f"{int(data['main']['feels_like'])}°C"),
            ("Humidity", f"{data['main']['humidity']}%"),
            ("Pressure", f"{data['main']['pressure']} hPa"),
            ("Wind Speed", f"{data['wind']['speed']} m/s"),
            ("Visibility", f"{data.get('visibility', 0) / 1000:.1f} km"),
            ("Cloudiness", f"{data['clouds']['all']}%")
        ]
        
        for i, (label, value) in enumerate(details):
            row = 3 + i // 2
            col = i % 2
            
            detail_frame = ctk.CTkFrame(self.weather_display, fg_color=MARVEL_COLORS['surface'])
            detail_frame.grid(row=row, column=col, padx=5, pady=2, sticky="ew")
            
            MarvelLabel(detail_frame, text=label, font_type='marvel').grid(row=0, column=0, padx=10, pady=(5, 0))
            MarvelLabel(detail_frame, text=value, font_type='marvel_bold').grid(row=1, column=0, padx=10, pady=(0, 5))
        
        self.current_city = data['name']
    
    def compare_cities(self):
        """Compare weather across multiple cities"""
        cities_text = self.cities_entry.get().strip()
        if not cities_text:
            messagebox.showwarning("Input Required", "Please enter city names separated by commas!")
            return
        
        cities = [city.strip() for city in cities_text.split(',') if city.strip()]
        if len(cities) < 2:
            messagebox.showwarning("Input Required", "Please enter at least 2 cities!")
            return
        
        # Clear previous results
        for widget in self.comparison_frame.winfo_children():
            widget.destroy()
        
        # Show loading
        loading_label = MarvelLabel(self.comparison_frame, text="⚡ Comparing cities...", font_type='marvel')
        loading_label.grid(row=0, column=0, pady=20)
        
        # Fetch comparison data in thread
        def fetch_comparison():
            try:
                results = self.weather_api.compare_cities(cities)
                self.root.after(0, lambda: self.display_comparison(results))
            except Exception as e:
                self.root.after(0, lambda: self.show_comparison_error(f"Failed to compare cities: {str(e)}"))
        
        threading.Thread(target=fetch_comparison, daemon=True).start()
    
    def display_comparison(self, results):
        """Display city comparison results"""
        for widget in self.comparison_frame.winfo_children():
            widget.destroy()
        
        self.comparison_frame.grid_columnconfigure(tuple(range(len(results))), weight=1)
        
        # Header
        header_label = MarvelLabel(
            self.comparison_frame,
            text="🏙️ CITY WEATHER COMPARISON",
            font_type='marvel_bold'
        )
        header_label.grid(row=0, column=0, columnspan=len(results), pady=10)
        
        # City columns
        for col, result in enumerate(results):
            city_frame = ctk.CTkFrame(self.comparison_frame, fg_color=MARVEL_COLORS['surface'])
            city_frame.grid(row=1, column=col, padx=5, pady=5, sticky="nsew")
            
            if result['error']:
                # Error display
                MarvelLabel(city_frame, text=result['city'], font_type='marvel_bold').grid(row=0, column=0, pady=5)
                MarvelLabel(
                    city_frame,
                    text="❌ Error",
                    text_color=MARVEL_COLORS['error']
                ).grid(row=1, column=0, pady=5)
                MarvelLabel(
                    city_frame,
                    text=result['error'][:30] + "..." if len(result['error']) > 30 else result['error'],
                    font_type='marvel',
                    wraplength=150
                ).grid(row=2, column=0, pady=5, padx=5)
            else:
                # Weather display
                data = result['data']
                
                # City name
                MarvelLabel(city_frame, text=result['city'], font_type='marvel_bold').grid(row=0, column=0, pady=(10, 5))
                
                # Temperature
                temp_frame = ctk.CTkFrame(city_frame, fg_color=MARVEL_COLORS['primary'])
                temp_frame.grid(row=1, column=0, pady=5, padx=5, sticky="ew")
                MarvelLabel(
                    temp_frame,
                    text=f"{int(data['main']['temp'])}°C",
                    font_type='marvel_large'
                ).grid(row=0, column=0, pady=5)
                
                # Description
                MarvelLabel(
                    city_frame,
                    text=data['weather'][0]['description'].title(),
                    font_type='marvel'
                ).grid(row=2, column=0, pady=2)
                
                # Key stats
                stats = [
                    f"Feels: {int(data['main']['feels_like'])}°C",
                    f"Humidity: {data['main']['humidity']}%",
                    f"Wind: {data['wind']['speed']} m/s"
                ]
                
                for i, stat in enumerate(stats):
                    MarvelLabel(city_frame, text=stat, font_type='marvel').grid(row=3+i, column=0, pady=1)
    
    def show_comparison_error(self, error_msg):
        """Show comparison error"""
        for widget in self.comparison_frame.winfo_children():
            widget.destroy()
        
        error_label = MarvelLabel(
            self.comparison_frame,
            text=f"❌ {error_msg}",
            text_color=MARVEL_COLORS['error']
        )
        error_label.grid(row=0, column=0, pady=20)
    
    def show_error(self, error_msg):
        """Show error message"""
        for widget in self.weather_display.winfo_children():
            widget.destroy()
        
        error_label = MarvelLabel(
            self.weather_display,
            text=f"❌ {error_msg}",
            text_color=MARVEL_COLORS['error']
        )
        error_label.grid(row=0, column=0, pady=20)

class MarvelCharacterWidget(ShieldGlassFrame):
    """Marvel character search and display widget"""
    
    def __init__(self, parent, marvel_api: MarvelAPI):
        super().__init__(parent, blur_strength="light")
        self.marvel_api = marvel_api
        self.current_character = None
        self.setup_ui()
    
    def setup_ui(self):
        """Setup character widget UI"""
        self.grid_columnconfigure(0, weight=1)
        
        # Title
        title = MarvelLabel(self, text="🦸‍♂️ MARVEL CHARACTER DATABASE", font_type='marvel_large')
        title.grid(row=0, column=0, pady=(10, 20), sticky="ew")
        
        # Search frame
        search_frame = ctk.CTkFrame(self, fg_color="transparent")
        search_frame.grid(row=1, column=0, sticky="ew", padx=10, pady=5)
        search_frame.grid_columnconfigure(0, weight=1)
        
        self.character_entry = MarvelEntry(search_frame, placeholder_text="Enter character name...")
        self.character_entry.grid(row=0, column=0, sticky="ew", padx=(0, 10))
        self.character_entry.bind("<Return>", lambda e: self.search_characters())
        
        search_btn = MarvelButton(search_frame, text="🔍 SEARCH", command=self.search_characters)
        search_btn.grid(row=0, column=1)
        
        # Results frame
        self.results_frame = ctk.CTkScrollableFrame(
            self,
            fg_color=MARVEL_COLORS['surface'],
            height=400
        )
        self.results_frame.grid(row=2, column=0, sticky="ew", padx=10, pady=10)
        self.results_frame.grid_columnconfigure(0, weight=1)
        
        # Show placeholder
        self.show_placeholder()
    
    def show_placeholder(self):
        """Show placeholder content"""
        for widget in self.results_frame.winfo_children():
            widget.destroy()
        
        placeholder = MarvelLabel(
            self.results_frame,
            text="🕷️ Search for your favorite Marvel characters above!",
            font_type='marvel'
        )
        placeholder.grid(row=0, column=0, pady=50)
    
    def search_characters(self):
        """Search for Marvel characters"""
        query = self.character_entry.get().strip()
        if not query:
            messagebox.showwarning("Input Required", "Please enter a character name!")
            return
        
        # Show loading
        self.show_loading("Searching Marvel database...")
        
        def fetch_characters():
            try:
                results = self.marvel_api.search_characters(query)
                self.root.after(0, lambda: self.display_characters(results))
            except Exception as e:
                self.root.after(0, lambda: self.show_error(f"Search failed: {str(e)}"))
        
        threading.Thread(target=fetch_characters, daemon=True).start()
    
    def show_loading(self, message="Loading..."):
        """Show loading message"""
        for widget in self.results_frame.winfo_children():
            widget.destroy()
        
        loading_label = MarvelLabel(self.results_frame, text=f"⚡ {message}", font_type='marvel')
        loading_label.grid(row=0, column=0, pady=50)
    
    def display_characters(self, results):
        """Display character search results"""
        for widget in self.results_frame.winfo_children():
            widget.destroy()
        
        characters = results.get('data', {}).get('results', [])
        
        if not characters:
            no_results = MarvelLabel(
                self.results_frame,
                text="No characters found. Try a different search term!",
                font_type='marvel'
            )
            no_results.grid(row=0, column=0, pady=50)
            return
        
        # Display characters
        for i, character in enumerate(characters):
            char_frame = ctk.CTkFrame(self.results_frame, fg_color=MARVEL_COLORS['background'])
            char_frame.grid(row=i, column=0, sticky="ew", padx=10, pady=5)
            char_frame.grid_columnconfigure(1, weight=1)
            
            # Character image placeholder
            img_frame = ctk.CTkFrame(char_frame, width=80, height=80, fg_color=MARVEL_COLORS['primary'])
            img_frame.grid(row=0, column=0, rowspan=3, padx=10, pady=10, sticky="nw")
            img_frame.grid_propagate(False)
            
            MarvelLabel(img_frame, text="🦸‍♂️", font_type='marvel_large').place(relx=0.5, rely=0.5, anchor="center")
            
            # Character name
            name_label = MarvelLabel(char_frame, text=character['name'], font_type='marvel_bold')
            name_label.grid(row=0, column=1, sticky="w", padx=10, pady=(10, 0))
            
            # Character description
            desc = character.get('description', 'No description available.')
            if len(desc) > 200:
                desc = desc[:200] + "..."
            
            desc_label = MarvelLabel(
                char_frame,
                text=desc,
                font_type='marvel',
                wraplength=400
            )
            desc_label.grid(row=1, column=1, sticky="w", padx=10, pady=2)
            
            # Comics count
            comics_count = character.get('comics', {}).get('available', 0)
            comics_label = MarvelLabel(
                char_frame,
                text=f"📚 {comics_count} comics available",
                font_type='marvel'
            )
            comics_label.grid(row=2, column=1, sticky="w", padx=10, pady=(0, 10))
            
            # View comics button
            if comics_count > 0:
                comics_btn = MarvelButton(
                    char_frame,
                    text="VIEW COMICS",
                    width=120,
                    command=lambda char_id=character['id'], name=character['name']: self.view_character_comics(char_id, name)
                )
                comics_btn.grid(row=0, column=2, rowspan=3, padx=10, pady=10)
    
    def view_character_comics(self, character_id, character_name):
        """View comics for a specific character"""
        self.show_loading(f"Loading comics for {character_name}...")
        
        def fetch_comics():
            try:
                results = self.marvel_api.get_character_comics(character_id)
                self.root.after(0, lambda: self.display_character_comics(results, character_name))
            except Exception as e:
                self.root.after(0, lambda: self.show_error(f"Failed to load comics: {str(e)}"))
        
        threading.Thread(target=fetch_comics, daemon=True).start()
    
    def display_character_comics(self, results, character_name):
        """Display character comics"""
        for widget in self.results_frame.winfo_children():
            widget.destroy()
        
        # Back button
        back_btn = MarvelButton(
            self.results_frame,
            text="⬅️ BACK TO SEARCH",
            command=self.show_placeholder
        )
        back_btn.grid(row=0, column=0, sticky="w", padx=10, pady=10)
        
        # Title
        title = MarvelLabel(
            self.results_frame,
            text=f"📚 {character_name} Comics",
            font_type='marvel_large'
        )
        title.grid(row=1, column=0, sticky="w", padx=10, pady=(0, 10))
        
        comics = results.get('data', {}).get('results', [])
        
        if not comics:
            no_comics = MarvelLabel(
                self.results_frame,
                text="No comics found for this character.",
                font_type='marvel'
            )
            no_comics.grid(row=2, column=0, pady=20)
            return
        
        # Display comics
        for i, comic in enumerate(comics):
            comic_frame = ctk.CTkFrame(self.results_frame, fg_color=MARVEL_COLORS['background'])
            comic_frame.grid(row=i+2, column=0, sticky="ew", padx=10, pady=5)
            comic_frame.grid_columnconfigure(1, weight=1)
            
            # Comic image placeholder
            img_frame = ctk.CTkFrame(comic_frame, width=60, height=80, fg_color=MARVEL_COLORS['accent'])
            img_frame.grid(row=0, column=0, rowspan=2, padx=10, pady=10, sticky="nw")
            img_frame.grid_propagate(False)
            
            MarvelLabel(img_frame, text="📖", font_type='marvel_large').place(relx=0.5, rely=0.5, anchor="center")
            
            # Comic title
            title_label = MarvelLabel(comic_frame, text=comic['title'], font_type='marvel_bold')
            title_label.grid(row=0, column=1, sticky="w", padx=10, pady=(10, 0))
            
            # Comic details
            details = []
            if comic.get('issueNumber'):
                details.append(f"Issue #{comic['issueNumber']}")
            if comic.get('pageCount'):
                details.append(f"{comic['pageCount']} pages")
            
            if details:
                details_text = " • ".join(details)
                details_label = MarvelLabel(comic_frame, text=details_text, font_type='marvel')
                details_label.grid(row=1, column=1, sticky="w", padx=10, pady=(0, 10))
    
    def show_error(self, error_msg):
        """Show error message"""
        for widget in self.results_frame.winfo_children():
            widget.destroy()
        
        error_label = MarvelLabel(
            self.results_frame,
            text=f"❌ {error_msg}",
            text_color=MARVEL_COLORS['error']
        )
        error_label.grid(row=0, column=0, pady=50)

class DataVisualizationWidget(ShieldGlassFrame):
    """Data visualization widget with charts"""
    
    def __init__(self, parent, weather_api: WeatherAPI):
        super().__init__(parent, blur_strength="light")
        self.weather_api = weather_api
        self.setup_ui()
    
    def setup_ui(self):
        """Setup visualization widget UI"""
        self.grid_columnconfigure(0, weight=1)
        
        # Title
        title = MarvelLabel(self, text="📊 DATA VISUALIZATION CENTER", font_type='marvel_large')
        title.grid(row=0, column=0, pady=(10, 20), sticky="ew")
        
        # Controls frame
        controls_frame = ctk.CTkFrame(self, fg_color="transparent")
        controls_frame.grid(row=1, column=0, sticky="ew", padx=10, pady=5)
        controls_frame.grid_columnconfigure(0, weight=1)
        
        self.viz_city_entry = MarvelEntry(controls_frame, placeholder_text="Enter city for forecast chart...")
        self.viz_city_entry.grid(row=0, column=0, sticky="ew", padx=(0, 10))
        self.viz_city_entry.bind("<Return>", lambda e: self.create_forecast_chart())
        
        chart_btn = MarvelButton(controls_frame, text="📈 CREATE CHART", command=self.create_forecast_chart)
        chart_btn.grid(row=0, column=1)
        
        # Chart frame
        self.chart_frame = ctk.CTkFrame(self, fg_color=MARVEL_COLORS['surface'], height=400)
        self.chart_frame.grid(row=2, column=0, sticky="ew", padx=10, pady=10)
        self.chart_frame.grid_propagate(False)
        
        # Show placeholder
        self.show_chart_placeholder()
    
    def show_chart_placeholder(self):
        """Show chart placeholder"""
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        
        placeholder = MarvelLabel(
            self.chart_frame,
            text="📊 Enter a city name above to generate weather forecast charts!",
            font_type='marvel'
        )
        placeholder.place(relx=0.5, rely=0.5, anchor="center")
    
    def create_forecast_chart(self):
        """Create weather forecast chart"""
        city = self.viz_city_entry.get().strip()
        if not city:
            messagebox.showwarning("Input Required", "Please enter a city name!")
            return
        
        # Show loading
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        
        loading_label = MarvelLabel(self.chart_frame, text="⚡ Generating chart...", font_type='marvel')
        loading_label.place(relx=0.5, rely=0.5, anchor="center")
        
        def fetch_and_chart():
            try:
                forecast_data = self.weather_api.get_forecast(city)
                self.root.after(0, lambda: self.display_forecast_chart(forecast_data, city))
            except Exception as e:
                self.root.after(0, lambda: self.show_chart_error(f"Chart generation failed: {str(e)}"))
        
        threading.Thread(target=fetch_and_chart, daemon=True).start()
    
    def display_forecast_chart(self, forecast_data, city):
        """Display forecast chart"""
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        
        # Extract data for chart
        forecasts = forecast_data['list'][:16]  # Next 2 days (8 forecasts per day)
        times = []
        temperatures = []
        humidity = []
        
        for forecast in forecasts:
            dt = datetime.fromtimestamp(forecast['dt'])
            times.append(dt.strftime('%m/%d %H:%M'))
            temperatures.append(forecast['main']['temp'])
            humidity.append(forecast['main']['humidity'])
        
        # Create matplotlib figure with Marvel styling
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 6), facecolor=MARVEL_COLORS['background'])
        fig.suptitle(f'Weather Forecast - {city}', color=MARVEL_COLORS['text_primary'], fontsize=14, fontweight='bold')
        
        # Temperature chart
        ax1.plot(times, temperatures, color=MARVEL_COLORS['primary'], linewidth=2, marker='o', markersize=4)
        ax1.set_title('Temperature (°C)', color=MARVEL_COLORS['text_primary'], fontsize=12)
        ax1.set_facecolor(MARVEL_COLORS['surface'])
        ax1.tick_params(colors=MARVEL_COLORS['text_secondary'])
        ax1.grid(True, alpha=0.3, color=MARVEL_COLORS['text_secondary'])
        
        # Humidity chart
        ax2.bar(times, humidity, color=MARVEL_COLORS['accent'], alpha=0.7)
        ax2.set_title('Humidity (%)', color=MARVEL_COLORS['text_primary'], fontsize=12)
        ax2.set_facecolor(MARVEL_COLORS['surface'])
        ax2.tick_params(colors=MARVEL_COLORS['text_secondary'])
        ax2.grid(True, alpha=0.3, color=MARVEL_COLORS['text_secondary'])
        
        # Style both axes
        for ax in [ax1, ax2]:
            ax.spines['bottom'].set_color(MARVEL_COLORS['text_secondary'])
            ax.spines['top'].set_color(MARVEL_COLORS['text_secondary'])
            ax.spines['right'].set_color(MARVEL_COLORS['text_secondary'])
            ax.spines['left'].set_color(MARVEL_COLORS['text_secondary'])
            
        # Rotate x-axis labels
        plt.setp(ax1.xaxis.get_majorticklabels(), rotation=45, ha='right')
        plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45, ha='right')
        
        plt.tight_layout()
        
        # Embed chart in tkinter
        canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
    
    def show_chart_error(self, error_msg):
        """Show chart error"""
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        
        error_label = MarvelLabel(
            self.chart_frame,
            text=f"❌ {error_msg}",
            text_color=MARVEL_COLORS['error']
        )
        error_label.place(relx=0.5, rely=0.5, anchor="center")

class SettingsWidget(ShieldGlassFrame):
    """Settings and configuration widget"""
    
    def __init__(self, parent, app):
        super().__init__(parent, blur_strength="light")
        self.app = app
        self.setup_ui()
    
    def setup_ui(self):
        """Setup settings UI"""
        self.grid_columnconfigure(0, weight=1)
        
        # Title
        title = MarvelLabel(self, text="⚙️ CONTROL PANEL", font_type='marvel_large')
        title.grid(row=0, column=0, pady=(10, 20), sticky="ew")
        
        # API Keys section
        api_frame = ShieldGlassFrame(self, blur_strength="light")
        api_frame.grid(row=1, column=0, sticky="ew", padx=10, pady=10)
        api_frame.grid_columnconfigure(1, weight=1)
        
        MarvelLabel(api_frame, text="🔑 API Configuration", font_type='marvel_bold').grid(row=0, column=0, columnspan=2, pady=10)
        
        # Weather API Key
        MarvelLabel(api_frame, text="Weather API Key:", font_type='marvel').grid(row=1, column=0, sticky="w", padx=10, pady=5)
        self.weather_api_entry = MarvelEntry(api_frame, show="*")
        self.weather_api_entry.grid(row=1, column=1, sticky="ew", padx=10, pady=5)
        
        # Marvel API Keys
        MarvelLabel(api_frame, text="Marvel Public Key:", font_type='marvel').grid(row=2, column=0, sticky="w", padx=10, pady=5)
        self.marvel_public_entry = MarvelEntry(api_frame)
        self.marvel_public_entry.grid(row=2, column=1, sticky="ew", padx=10, pady=5)
        
        MarvelLabel(api_frame, text="Marvel Private Key:", font_type='marvel').grid(row=3, column=0, sticky="w", padx=10, pady=5)
        self.marvel_private_entry = MarvelEntry(api_frame, show="*")
        self.marvel_private_entry.grid(row=3, column=1, sticky="ew", padx=10, pady=5)
        
        # Save button
        save_btn = MarvelButton(api_frame, text="💾 SAVE CONFIG", command=self.save_config)
        save_btn.grid(row=4, column=0, columnspan=2, pady=20)
        
        # Theme section
        theme_frame = ShieldGlassFrame(self, blur_strength="light")
        theme_frame.grid(row=2, column=0, sticky="ew", padx=10, pady=10)
        
        MarvelLabel(theme_frame, text="🎨 Theme Settings", font_type='marvel_bold').grid(row=0, column=0, pady=10)
        
        # Color scheme selector
        colors_frame = ctk.CTkFrame(theme_frame, fg_color="transparent")
        colors_frame.grid(row=1, column=0, sticky="ew", padx=10, pady=5)
        
        for i, (name, color) in enumerate([("Primary", MARVEL_COLORS['primary']), ("Secondary", MARVEL_COLORS['secondary']), ("Accent", MARVEL_COLORS['accent'])]):
            color_frame = ctk.CTkFrame(colors_frame, fg_color=color, width=50, height=30)
            color_frame.grid(row=0, column=i, padx=5)
            color_frame.grid_propagate(False)
            
            MarvelLabel(colors_frame, text=name, font_type='marvel').grid(row=1, column=i, padx=5, pady=2)
        
        # About section
        about_frame = ShieldGlassFrame(self, blur_strength="light")
        about_frame.grid(row=3, column=0, sticky="ew", padx=10, pady=10)
        
        MarvelLabel(about_frame, text="ℹ️ About", font_type='marvel_bold').grid(row=0, column=0, pady=(10, 5))
        
        about_text = """Marvel Weather Dashboard v2.0
        Powered by OpenWeatherMap & Marvel APIs
        Built with CustomTkinter & Python
        
        Features:
        • Real-time weather data
        • City comparisons
        • Marvel character database
        • Data visualizations
        • Glass morphism UI"""
        
        MarvelLabel(about_frame, text=about_text, font_type='marvel', justify="left").grid(row=1, column=0, padx=10, pady=(0, 10))
    
    def save_config(self):
        """Save configuration (placeholder)"""
        messagebox.showinfo("Configuration", "Configuration saved! (Feature in development)")

class EnhancedHeaderBar(ShieldGlassFrame):
    """Enhanced header bar with navigation"""
    
    def __init__(self, parent, app):
        super().__init__(parent, blur_strength="medium")
        self.app = app
        self.setup_ui()
    
    def setup_ui(self):
        """Setup header UI"""
        self.grid_columnconfigure(1, weight=1)
        
        # Logo/Title section
        logo_frame = ctk.CTkFrame(self, fg_color="transparent")
        logo_frame.grid(row=0, column=0, sticky="w", padx=20, pady=10)
        
        MarvelLabel(logo_frame, text="🦸‍♂️", font_type='marvel_xl').grid(row=0, column=0, padx=(0, 10))
        MarvelLabel(logo_frame, text="MARVEL WEATHER\nDASHBOARD", font_type='marvel_large').grid(row=0, column=1)
        
        # Navigation buttons
        nav_frame = ctk.CTkFrame(self, fg_color="transparent")
        nav_frame.grid(row=0, column=1, sticky="e", padx=20, pady=10)
        
        nav_buttons = [
            ("🌤️ Weather", lambda: self.app.show_tab("weather")),
            ("🦸‍♂️ Characters", lambda: self.app.show_tab("characters")),
            ("📊 Charts", lambda: self.app.show_tab("charts")),
            ("🎯 Mission Control", lambda: self.app.show_tab("mission")),
            ("🎬 MCU Timeline", lambda: self.app.show_tab("mcu")),
            ("⚙️ Settings", lambda: self.app.show_tab("settings"))
        ]
        
        for i, (text, command) in enumerate(nav_buttons):
            btn = MarvelButton(nav_frame, text=text, command=command, width=120)
            btn.grid(row=0, column=i, padx=5)
        
        # Status indicator
        self.status_label = MarvelLabel(self, text="🟢 Ready", font_type='marvel')
        self.status_label.grid(row=0, column=2, sticky="e", padx=20, pady=10)
    
    def update_status(self, message, status_type="info"):
        """Update status message"""
        status_icons = {"info": "🟢", "loading": "🔄", "error": "🔴", "warning": "🟡"}
        icon = status_icons.get(status_type, "🟢")
        self.status_label.configure(text=f"{icon} {message}")

class EnhancedMarvelDashboardApp:
    """Main application class"""
    
    def __init__(self, api_key: str = None, marvel_public: str = None, marvel_private: str = None):
        # Set dark theme
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Initialize APIs
        self.weather_api = WeatherAPI(api_key) if api_key else None
        self.marvel_api = MarvelAPI(marvel_public, marvel_private) if marvel_public and marvel_private else None
        
        # Create main window
        self.root = ctk.CTk()
        self.root.title("Marvel Weather Dashboard v2.0")
        self.root.geometry("1400x900")
        self.root.configure(fg_color=MARVEL_COLORS['background'])
        
        # Store reference for threading
        for widget_class in [WeatherWidget, MarvelCharacterWidget, DataVisualizationWidget]:
            widget_class.root = self.root
        
        self.current_tab = "weather"
        self.widgets = {}
        
        self.create_marvel_ui()
    
    def create_marvel_ui(self):
        """Create the enhanced Marvel-themed UI"""
        # Main container
        self.main_container = ctk.CTkFrame(self.root, fg_color="transparent")
        self.main_container.pack(fill="both", expand=True, padx=10, pady=10)
        self.main_container.grid_columnconfigure(0, weight=1)
        self.main_container.grid_rowconfigure(1, weight=1)
        
        # Header
        self.header = EnhancedHeaderBar(self.main_container, self)
        self.header.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        
        # Content area
        self.content_frame = ctk.CTkFrame(self.main_container, fg_color="transparent")
        self.content_frame.grid(row=1, column=0, sticky="nsew")
        self.content_frame.grid_columnconfigure(0, weight=1)
        self.content_frame.grid_rowconfigure(0, weight=1)
        
        # Create widgets
        self.create_widgets()
        
        # Show initial tab
        self.show_tab("weather")
    
    def create_widgets(self):
        """Create all dashboard widgets"""
        if self.weather_api:
            self.widgets['weather'] = WeatherWidget(self.content_frame, self.weather_api)
            self.widgets['charts'] = DataVisualizationWidget(self.content_frame, self.weather_api)
            self.widgets['mission'] = MissionControlWidget(self.content_frame, self.weather_api)
        
        if self.marvel_api:
            self.widgets['characters'] = MarvelCharacterWidget(self.content_frame, self.marvel_api)
        
        self.widgets['mcu'] = MCUTimelineWidget(self.content_frame)
        self.widgets['settings'] = SettingsWidget(self.content_frame, self)
        
        # Initially hide all widgets
        for widget in self.widgets.values():
            widget.grid_remove()
    
    def show_tab(self, tab_name):
        """Show specific tab"""
        # Hide all widgets
        for widget in self.widgets.values():
            widget.grid_remove()
        
        # Show selected widget
        if tab_name in self.widgets:
            self.widgets[tab_name].grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
            self.current_tab = tab_name
            
            # Update status
            tab_names = {
                "weather": "Weather Center Active",
                "characters": "Character Database Active",
                "charts": "Data Visualization Active",
                "mission": "Mission Control Active",
                "mcu": "MCU Timeline Active",
                "settings": "Control Panel Active"
            }
            self.header.update_status(tab_names.get(tab_name, "Ready"))
        else:
            # Show message for unavailable features
            unavailable_frame = ctk.CTkFrame(self.content_frame, fg_color=MARVEL_COLORS['surface'])
            unavailable_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
            
            if tab_name == "weather" and not self.weather_api:
                message = "🌤️ Weather features require a valid OpenWeatherMap API key.\nPlease configure it in Settings."
            elif tab_name == "characters" and not self.marvel_api:
                message = "🦸‍♂️ Marvel features require valid Marvel API keys.\nPlease configure them in Settings."
            elif tab_name == "mission" and not self.weather_api:
                message = "🎯 Mission Control requires a valid OpenWeatherMap API key.\nPlease configure it in Settings."
            else:
                message = f"📋 {tab_name.title()} feature coming soon!"
            
            MarvelLabel(unavailable_frame, text=message, font_type='marvel_large').place(relx=0.5, rely=0.5, anchor="center")
    
    def run(self):
        """Start the application"""
        try:
            print("🦸‍♂️ Marvel Weather Dashboard v2.0 Starting...")
            print("🎨 Marvel font loaded successfully!" if font_manager.fonts else "⚠️ Using fallback fonts")
            self.root.mainloop()
        except Exception as e:
            print(f"❌ Application error: {e}")
            messagebox.showerror("Application Error", f"An error occurred: {str(e)}")

def main():
    """Main function"""
    # API Keys - Replace with your actual keys
    API_KEY = "your_openweathermap_api_key_here"  # OpenWeatherMap API key
    MARVEL_PUBLIC_KEY = "your_marvel_public_key_here"  # Marvel public key
    MARVEL_PRIVATE_KEY = "your_marvel_private_key_here"  # Marvel private key
    
    # Create and run the application
    app = EnhancedMarvelDashboardApp(
        api_key=API_KEY,
        marvel_public=MARVEL_PUBLIC_KEY,
        marvel_private=MARVEL_PRIVATE_KEY
    )
    app.run()

if __name__ == "__main__":
    main()
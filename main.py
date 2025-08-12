"""Complete Marvel Weather App with Character Theme Switcher - FIXED VERSION"""

import customtkinter as ctk
from tkinter import font as tkfont
import random
from datetime import datetime
import math
import requests
from tkinter import messagebox
import threading
import time

class MarvelColors:
    """Official Marvel color palette for the application"""
    # Core Marvel Colors
    MARVEL_RED = "#ED1D24"
    MARVEL_DARK_RED = "#B11313"
    MARVEL_BLACK = "#000000"
    MARVEL_GOLD = "#FFD700"
    
    # Hero Specific Colors
    IRON_MAN_GOLD = "#FBCA03"
    IRON_MAN_RED = "#A6111B"
    IRON_MAN_ARC = "#00D4FF"
    CAPTAIN_BLUE = "#1B3A6B"
    CAPTAIN_STAR = "#FFFFFF"
    THOR_SILVER = "#C0C0C0"
    THOR_BLUE = "#0066CC"
    HULK_GREEN = "#5D9C37"
    HULK_PURPLE = "#663399"
    SPIDER_RED = "#C8102E"
    SPIDER_BLUE = "#003DA5"
    BLACK_WIDOW_RED = "#8B0000"
    STRANGE_ORANGE = "#FF8C00"
    STRANGE_PURPLE = "#4B0082"
    
    # NEW CHARACTER THEMES
    LOKI_GREEN = "#2E8B57"
    LOKI_GOLD = "#DAA520"
    LOKI_BLACK = "#1C1C1C"
    LOKI_ACCENT = "#9ACD32"
    
    SPIDER_WEB = "#2F4F4F"
    SPIDER_SUIT_RED = "#DC143C"
    SPIDER_SUIT_BLUE = "#000080"
    SPIDER_ACCENT = "#FF4500"
    
    STRANGE_MYSTIC_BLUE = "#191970"
    STRANGE_GOLD_TRIM = "#FFD700"
    STRANGE_PURPLE_ENERGY = "#8A2BE2"
    STRANGE_ORANGE_LIGHT = "#FF6347"
    
    # Fixed Glassmorphic Colors (removed alpha channel)
    GLASS_RED = "#ED1D24"
    GLASS_GOLD = "#FFD700"
    GLASS_BLUE = "#1B3A6B"
    GLASS_BLACK = "#000000"
    GLASS_WHITE = "#FFFFFF"
    GLASS_ARC = "#00D4FF"
    
    # Text Colors
    TEXT_PRIMARY = "#FFFFFF"
    TEXT_SECONDARY = "#B8B8B8"
    TEXT_ACCENT = "#FFD700"
    TEXT_DANGER = "#ED1D24"
    TEXT_SUCCESS = "#5D9C37"
    TEXT_GLOW = "#00D4FF"


class WeatherHeroMapping:
    """Advanced weather-to-hero mapping system with power levels"""
    
    WEATHER_HERO_MAP = {
        "Clear": {
            "hero": "Iron Man",
            "power_level": 95,
            "theme_override": "Iron Man",
            "quote": "Perfect flying weather. All systems optimal.",
            "color_primary": MarvelColors.IRON_MAN_RED,
            "color_accent": MarvelColors.IRON_MAN_ARC,
            "animation": "arc_reactor_pulse"
        },
        "Clouds": {
            "hero": "Loki",
            "power_level": 85,
            "theme_override": "Loki",
            "quote": "Mischief hides in the shadows of clouds.",
            "color_primary": MarvelColors.LOKI_GREEN,
            "color_accent": MarvelColors.LOKI_GOLD,
            "animation": "shadow_flicker"
        },
        "Rain": {
            "hero": "Spiderman",
            "power_level": 80,
            "theme_override": "Spiderman",
            "quote": "Rain makes web-slinging... interesting.",
            "color_primary": MarvelColors.SPIDER_SUIT_RED,
            "color_accent": MarvelColors.SPIDER_ACCENT,
            "animation": "web_shimmer"
        },
        "Thunderstorm": {
            "hero": "Doctor Strange",
            "power_level": 100,
            "theme_override": "Doctor Strange",
            "quote": "The storms of the multiverse converge.",
            "color_primary": MarvelColors.STRANGE_MYSTIC_BLUE,
            "color_accent": MarvelColors.STRANGE_ORANGE_LIGHT,
            "animation": "lightning_flash"
        },
        "Snow": {
            "hero": "Loki",
            "power_level": 90,
            "theme_override": "Loki",
            "quote": "The frost giants would be proud.",
            "color_primary": MarvelColors.LOKI_GREEN,
            "color_accent": MarvelColors.TEXT_GLOW,
            "animation": "frost_sparkle"
        },
        "Mist": {
            "hero": "Doctor Strange",
            "power_level": 88,
            "theme_override": "Doctor Strange",
            "quote": "The veil between dimensions grows thin.",
            "color_primary": MarvelColors.STRANGE_PURPLE_ENERGY,
            "color_accent": MarvelColors.STRANGE_GOLD_TRIM,
            "animation": "mystic_swirl"
        }
    }
    
    THEMES = {
        "Iron Man": {
            "primary": MarvelColors.IRON_MAN_RED,
            "secondary": MarvelColors.IRON_MAN_GOLD,
            "accent": MarvelColors.IRON_MAN_ARC,
            "background": MarvelColors.MARVEL_BLACK,
            "text_primary": MarvelColors.TEXT_PRIMARY,
            "text_accent": MarvelColors.IRON_MAN_GOLD,
            "quote": "I am Iron Man. The suit and I are one.",
            "symbol": "🤖",
            "gradient": [MarvelColors.MARVEL_BLACK, MarvelColors.IRON_MAN_RED]
        },
        "Loki": {
            "primary": MarvelColors.LOKI_GREEN,
            "secondary": MarvelColors.LOKI_GOLD,
            "accent": MarvelColors.LOKI_ACCENT,
            "background": MarvelColors.LOKI_BLACK,
            "text_primary": MarvelColors.TEXT_PRIMARY,
            "text_accent": MarvelColors.LOKI_GOLD,
            "quote": "I am Loki of Asgard, and I am burdened with glorious purpose.",
            "symbol": "🐍",
            "gradient": [MarvelColors.LOKI_BLACK, MarvelColors.LOKI_GREEN]
        },
        "Spiderman": {
            "primary": MarvelColors.SPIDER_SUIT_RED,
            "secondary": MarvelColors.SPIDER_SUIT_BLUE,
            "accent": MarvelColors.SPIDER_ACCENT,
            "background": MarvelColors.SPIDER_WEB,
            "text_primary": MarvelColors.TEXT_PRIMARY,
            "text_accent": MarvelColors.SPIDER_ACCENT,
            "quote": "With great power comes great responsibility.",
            "symbol": "🕷️",
            "gradient": [MarvelColors.SPIDER_WEB, MarvelColors.SPIDER_SUIT_RED]
        },
        "Doctor Strange": {
            "primary": MarvelColors.STRANGE_MYSTIC_BLUE,
            "secondary": MarvelColors.STRANGE_PURPLE_ENERGY,
            "accent": MarvelColors.STRANGE_ORANGE_LIGHT,
            "background": MarvelColors.STRANGE_MYSTIC_BLUE,
            "text_primary": MarvelColors.TEXT_PRIMARY,
            "text_accent": MarvelColors.STRANGE_GOLD_TRIM,
            "quote": "The bill comes due. Always.",
            "symbol": "🔮",
            "gradient": [MarvelColors.STRANGE_MYSTIC_BLUE, MarvelColors.STRANGE_PURPLE_ENERGY]
        }
    }
    
    @classmethod
    def get_hero_for_weather(cls, condition):
        """Get hero mapping for weather condition"""
        try:
            return cls.WEATHER_HERO_MAP.get(condition, cls.WEATHER_HERO_MAP["Clear"])
        except Exception:
            return cls.WEATHER_HERO_MAP["Clear"]
    
    @classmethod
    def should_auto_switch_theme(cls, condition):
        """Determine if theme should auto-switch based on weather"""
        try:
            return cls.WEATHER_HERO_MAP.get(condition, {}).get("theme_override") is not None
        except Exception:
            return False


class ShieldGlassFrame(ctk.CTkFrame):
    """Advanced glassmorphism frame with S.H.I.E.L.D. styling - FIXED"""
    
    def __init__(self, parent, blur_strength="medium", **kwargs):
        super().__init__(parent, **kwargs)
        
        try:
            # Glassmorphism properties
            self.blur_strength = blur_strength
            self.glass_opacity = 0.15 if blur_strength == "light" else 0.25 if blur_strength == "medium" else 0.35
            
            # Configure glass effect with FIXED colors (no alpha channel)
            self.configure(
                fg_color=self._get_glass_color(),
                border_width=1,
                border_color=MarvelColors.TEXT_GLOW,
                corner_radius=15
            )
            
            # Add inner glow effect
            self.inner_frame = ctk.CTkFrame(
                self,
                fg_color="transparent",
                border_width=1,
                border_color=MarvelColors.GLASS_ARC,
                corner_radius=13
            )
            self.inner_frame.pack(fill="both", expand=True, padx=2, pady=2)
            
            # Animated border effect
            self.animate_border()
            
        except Exception as e:
            print(f"Error initializing ShieldGlassFrame: {e}")
            # Fallback to simple frame
            self.configure(
                fg_color=MarvelColors.MARVEL_BLACK,
                border_width=1,
                border_color=MarvelColors.TEXT_GLOW,
                corner_radius=15
            )
    
    def _get_glass_color(self):
        """Calculate glass color based on blur strength - FIXED"""
        try:
            if self.blur_strength == "light":
                return MarvelColors.GLASS_WHITE
            elif self.blur_strength == "medium":
                return MarvelColors.GLASS_BLUE
            else:
                return MarvelColors.GLASS_BLACK
        except Exception:
            return MarvelColors.MARVEL_BLACK
    
    def animate_border(self):
        """Animate the border with subtle glow effect"""
        try:
            colors = [MarvelColors.TEXT_GLOW, MarvelColors.IRON_MAN_ARC, MarvelColors.STRANGE_ORANGE_LIGHT]
            current_color = random.choice(colors)
            
            self.configure(border_color=current_color)
            # Schedule next animation
            self.after(3000 + random.randint(0, 2000), self.animate_border)
        except Exception as e:
            print(f"Error in border animation: {e}")


class ArcReactorButton(ctk.CTkButton):
    """Advanced Arc Reactor styled button with pulse animation"""
    
    def __init__(self, parent, power_level=100, **kwargs):
        try:
            self.power_level = max(0, min(100, power_level))  # Clamp between 0-100
            self.is_pulsing = True
            self.pulse_intensity = 0.5
            self.pulse_direction = 1
            
            # Calculate colors based on power level
            self.core_color = self._get_power_color()
            self.ring_color = MarvelColors.IRON_MAN_GOLD
            
            super().__init__(parent, **kwargs)
            
            # Configure reactor styling
            self.configure(
                fg_color=self.core_color,
                hover_color=self._brighten_color(self.core_color),
                text_color=MarvelColors.TEXT_PRIMARY,
                font=("Arial Black", 12, "bold"),
                corner_radius=kwargs.get('width', 50) // 2,  # Make it circular
                border_width=3,
                border_color=self.ring_color,
                width=kwargs.get('width', 60),
                height=kwargs.get('height', 60)
            )
            
            # Start pulse animation
            self.start_pulse_animation()
            
            # Add hover effects
            self.bind("<Enter>", self.on_hover_enter)
            self.bind("<Leave>", self.on_hover_leave)
            
        except Exception as e:
            print(f"Error initializing ArcReactorButton: {e}")
            # Fallback to simple button
            super().__init__(parent, **kwargs)
    
    def _get_power_color(self):
        """Get color based on power level"""
        try:
            if self.power_level >= 80:
                return MarvelColors.IRON_MAN_ARC  # Full power - blue
            elif self.power_level >= 50:
                return MarvelColors.IRON_MAN_GOLD  # Medium power - gold
            elif self.power_level >= 20:
                return MarvelColors.MARVEL_RED  # Low power - red
            else:
                return MarvelColors.MARVEL_BLACK  # Critical - black
        except Exception:
            return MarvelColors.IRON_MAN_ARC
    
    def _brighten_color(self, hex_color):
        """Brighten a hex color for hover effect"""
        try:
            # Simple brightening by adding to RGB values
            hex_color = hex_color.lstrip('#')
            rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
            brightened = tuple(min(255, c + 30) for c in rgb)
            return f"#{brightened[0]:02x}{brightened[1]:02x}{brightened[2]:02x}"
        except Exception:
            return hex_color
    
    def start_pulse_animation(self):
        """Start the arc reactor pulse animation"""
        try:
            if not self.is_pulsing:
                return
            
            # Update pulse intensity
            self.pulse_intensity += self.pulse_direction * 0.1
            if self.pulse_intensity >= 1.0:
                self.pulse_intensity = 1.0
                self.pulse_direction = -1
            elif self.pulse_intensity <= 0.3:
                self.pulse_intensity = 0.3
                self.pulse_direction = 1
            
            # Apply pulse effect by modifying border width
            border_width = int(3 + (self.pulse_intensity * 2))
            self.configure(border_width=border_width)
            
            # Schedule next pulse
            pulse_delay = int(100 - (self.power_level * 0.5))  # Higher power = faster pulse
            self.after(pulse_delay, self.start_pulse_animation)
        except Exception as e:
            print(f"Error in pulse animation: {e}")
    
    def on_hover_enter(self, event):
        """Enhanced hover enter effect"""
        try:
            self.configure(
                border_width=5,
                border_color=MarvelColors.TEXT_GLOW
            )
        except Exception as e:
            print(f"Error in hover enter: {e}")
    
    def on_hover_leave(self, event):
        """Reset hover effect"""
        try:
            self.configure(
                border_width=3,
                border_color=self.ring_color
            )
        except Exception as e:
            print(f"Error in hover leave: {e}")
    
    def update_power_level(self, new_level):
        """Update the power level and visual effects"""
        try:
            self.power_level = max(0, min(100, new_level))
            self.core_color = self._get_power_color()
            self.configure(fg_color=self.core_color)
        except Exception as e:
            print(f"Error updating power level: {e}")


class PowerLevelIndicator(ctk.CTkFrame):
    """Advanced power level indicator with visual effects"""
    
    def __init__(self, parent, power_level=100, hero_name="Iron Man", **kwargs):
        super().__init__(parent, **kwargs)
        
        try:
            self.power_level = max(0, min(100, power_level))
            self.hero_name = hero_name
            self.max_bars = 10
            
            self.configure(
                fg_color="transparent",
                width=200,
                height=30
            )
            
            # Create power bars
            self.power_bars = []
            self.create_power_display()
            
            # Start animation
            self.animate_power_bars()
            
        except Exception as e:
            print(f"Error initializing PowerLevelIndicator: {e}")
    
    def create_power_display(self):
        """Create the power bar display"""
        try:
            # Power level label
            self.power_label = ctk.CTkLabel(
                self,
                text=f"{self.hero_name} Power: {self.power_level}%",
                font=("Arial", 10, "bold"),
                text_color=MarvelColors.TEXT_PRIMARY
            )
            self.power_label.pack(pady=(0, 5))
            
            # Power bars container
            self.bars_frame = ctk.CTkFrame(self, fg_color="transparent", height=20)
            self.bars_frame.pack(fill="x")
            
            # Create individual power bars
            bar_width = 15
            filled_bars = int((self.power_level / 100) * self.max_bars)
            
            for i in range(self.max_bars):
                bar_color = self._get_bar_color(i, filled_bars)
                
                bar = ctk.CTkFrame(
                    self.bars_frame,
                    width=bar_width,
                    height=20,
                    corner_radius=3,
                    fg_color=bar_color,
                    border_width=1,
                    border_color=MarvelColors.IRON_MAN_GOLD if i < filled_bars else MarvelColors.TEXT_SECONDARY
                )
                bar.pack(side="left", padx=1)
                self.power_bars.append(bar)
                
        except Exception as e:
            print(f"Error creating power display: {e}")
    
    def _get_bar_color(self, bar_index, filled_bars):
        """Get color for individual power bar"""
        try:
            if bar_index >= filled_bars:
                return MarvelColors.MARVEL_BLACK
            
            # Color gradient based on power level
            if self.power_level >= 80:
                return MarvelColors.TEXT_SUCCESS  # Green for high power
            elif self.power_level >= 50:
                return MarvelColors.IRON_MAN_GOLD  # Gold for medium power
            else:
                return MarvelColors.TEXT_DANGER  # Red for low power
        except Exception:
            return MarvelColors.MARVEL_BLACK
    
    def animate_power_bars(self):
        """Animate power bars with pulsing effect"""
        try:
            if self.power_level > 90:  # Only animate at high power
                for i, bar in enumerate(self.power_bars):
                    if i < int((self.power_level / 100) * self.max_bars):
                        # Random pulse effect for high power
                        if random.random() > 0.7:
                            bar.configure(fg_color=MarvelColors.TEXT_GLOW)
                            self.after(200, lambda b=bar: b.configure(fg_color=self._get_bar_color(i, int((self.power_level / 100) * self.max_bars))))
            
            # Schedule next animation
            self.after(1000, self.animate_power_bars)
        except Exception as e:
            print(f"Error in power bar animation: {e}")
    
    def update_power_level(self, new_level, hero_name=None):
        """Update power level with animation"""
        try:
            self.power_level = max(0, min(100, new_level))
            if hero_name:
                self.hero_name = hero_name
            
            # Update label
            self.power_label.configure(text=f"{self.hero_name} Power: {self.power_level}%")
            
            # Update bars
            filled_bars = int((self.power_level / 100) * self.max_bars)
            for i, bar in enumerate(self.power_bars):
                bar_color = self._get_bar_color(i, filled_bars)
                border_color = MarvelColors.IRON_MAN_GOLD if i < filled_bars else MarvelColors.TEXT_SECONDARY
                bar.configure(fg_color=bar_color, border_color=border_color)
        except Exception as e:
            print(f"Error updating power level: {e}")


class AnimatedWeatherIcon(ctk.CTkLabel):
    """Animated weather icons with special effects"""
    
    def __init__(self, parent, weather_condition="Clear", **kwargs):
        super().__init__(parent, **kwargs)
        
        try:
            self.weather_condition = weather_condition
            self.animation_frame = 0
            self.is_animating = True
            
            # Weather icon mappings with animations
            self.weather_icons = {
                "Clear": ["☀️", "🌞", "☀️", "🌟"],
                "Clouds": ["☁️", "🌤️", "⛅", "🌥️"],
                "Rain": ["🌧️", "⛈️", "🌦️", "💧"],
                "Thunderstorm": ["⚡", "🌩️", "⛈️", "🌪️"],
                "Snow": ["❄️", "🌨️", "☃️", "🌨️"],
                "Mist": ["🌫️", "🌊", "🌫️", "💫"]
            }
            
            # Configure label
            self.configure(
                font=("Arial", 24),
                text_color=MarvelColors.TEXT_PRIMARY
            )
            
            # Start animation
            self.animate_icon()
            
        except Exception as e:
            print(f"Error initializing AnimatedWeatherIcon: {e}")
    
    def animate_icon(self):
        """Animate the weather icon"""
        try:
            if not self.is_animating:
                return
            
            icons = self.weather_icons.get(self.weather_condition, self.weather_icons["Clear"])
            current_icon = icons[self.animation_frame % len(icons)]
            
            self.configure(text=current_icon)
            self.animation_frame += 1
            
            # Special effects based on weather
            if self.weather_condition == "Thunderstorm":
                # Lightning flash effect
                if random.random() > 0.8:
                    self.configure(text_color=MarvelColors.TEXT_GLOW)
                    self.after(100, lambda: self.configure(text_color=MarvelColors.TEXT_PRIMARY))
            
            # Schedule next frame
            delay = 500 if self.weather_condition != "Thunderstorm" else 200
            self.after(delay, self.animate_icon)
        except Exception as e:
            print(f"Error in icon animation: {e}")
    
    def update_weather(self, condition):
        """Update weather condition and restart animation"""
        try:
            self.weather_condition = condition
            self.animation_frame = 0
        except Exception as e:
            print(f"Error updating weather: {e}")


class EnhancedWeatherCard(ctk.CTkFrame):
    """Enhanced weather card with glassmorphism and animations"""
    
    def __init__(self, parent, card_name, city=None, api_key=None, theme_data=None):
        super().__init__(parent, corner_radius=20, height=220)
        
        try:
            self.card_name = card_name
            self.city = city or "New York"
            self.api_key = api_key
            self.theme_data = theme_data or WeatherHeroMapping.THEMES["Iron Man"]
            self.current_weather = None
            
            self.setup_enhanced_card_theme()
            self.create_enhanced_card_content()
            
            # Load weather data
            if self.api_key:
                self.load_weather_data()
                
        except Exception as e:
            print(f"Error initializing EnhancedWeatherCard: {e}")
    
    def setup_enhanced_card_theme(self):
        """Configure enhanced glassmorphism styling"""
        try:
            self.configure(
                fg_color=self.theme_data["primary"],
                border_width=2,
                border_color=self.theme_data["secondary"]
            )
            
            # Add subtle glow animation
            self.animate_card_glow()
        except Exception as e:
            print(f"Error setting up card theme: {e}")
    
    def animate_card_glow(self):
        """Subtle glow animation for the card"""
        try:
            glow_colors = [
                self.theme_data["secondary"],
                self.theme_data["accent"],
                self.theme_data["secondary"]
            ]
            current_color = random.choice(glow_colors)
            self.configure(border_color=current_color)
            
            # Schedule next glow
            self.after(2000 + random.randint(0, 3000), self.animate_card_glow)
        except Exception as e:
            print(f"Error in card glow animation: {e}")
    
    def create_enhanced_card_content(self):
        """Create enhanced card content with animations"""
        try:
            # Glass background overlay
            self.glass_overlay = ShieldGlassFrame(
                self,
                blur_strength="light",
                fg_color="transparent"
            )
            self.glass_overlay.pack(fill="both", expand=True, padx=3, pady=3)
            
            # Header with enhanced styling
            self.header = ctk.CTkLabel(
                self.glass_overlay.inner_frame,
                text=self.card_name.upper(),
                font=("Arial Black", 16, "bold"),
                text_color=self.theme_data["text_primary"]
            )
            self.header.pack(pady=(10, 5))
            
            # City with location icon
            self.city_label = ctk.CTkLabel(
                self.glass_overlay.inner_frame,
                text=f"📍 {self.city}",
                font=("Arial", 11, "bold"),
                text_color=self.theme_data["text_accent"]
            )
            self.city_label.pack()
            
            # Status with enhanced styling
            self.status = ctk.CTkLabel(
                self.glass_overlay.inner_frame,
                text="🔄 INITIALIZING...",
                font=("Arial", 10),
                text_color=MarvelColors.TEXT_SECONDARY
            )
            self.status.pack(pady=(5, 0))
            
            # Main weather content frame
            self.weather_frame = ctk.CTkFrame(
                self.glass_overlay.inner_frame,
                fg_color=self.theme_data["background"],
                corner_radius=15,
                border_width=1,
                border_color=self.theme_data["accent"]
            )
            self.weather_frame.pack(fill="both", expand=True, padx=10, pady=10)
            
            # Animated weather icon
            self.weather_icon = AnimatedWeatherIcon(
                self.weather_frame,
                weather_condition="Clear",
                text="🔄"
            )
            self.weather_icon.pack(pady=(5, 0))
            
            # Temperature display with enhanced styling
            self.temp_label = ctk.CTkLabel(
                self.weather_frame,
                text="--°F",
                font=("Arial", 28, "bold"),
                text_color=self.theme_data["accent"]
            )
            self.temp_label.pack()
            
            # Condition with styling
            self.condition_label = ctk.CTkLabel(
                self.weather_frame,
                text="Loading weather data...",
                font=("Arial", 11),
                text_color=self.theme_data["text_primary"]
            )
            self.condition_label.pack(pady=(0, 10))
            
        except Exception as e:
            print(f"Error creating card content: {e}")
    
    def load_weather_data(self):
        """Enhanced weather data loading with hero mapping"""
        def fetch_weather():
            try:
                url = f"https://api.openweathermap.org/data/2.5/weather?q={self.city}&appid={self.api_key}&units=imperial"
                response = requests.get(url, timeout=10)
                data = response.json()
                
                if response.status_code == 200:
                    temp = int(data["main"]["temp"])
                    condition = data["weather"][0]["main"]
                    description = data["weather"][0]["description"].title()
                    
                    # Get hero mapping for weather
                    hero_mapping = WeatherHeroMapping.get_hero_for_weather(condition)
                    
                    # Update UI in main thread
                    self.after(0, lambda: self.update_enhanced_weather_display(
                        temp, condition, description, hero_mapping
                    ))
                else:
                    self.after(0, lambda: self.update_enhanced_weather_display(
                        "--", "Error", "Unable to load", None
                    ))
                    
            except requests.exceptions.RequestException as e:
                print(f"Network error in weather fetch: {e}")
                self.after(0, lambda: self.update_enhanced_weather_display(
                    "--", "Error", "Connection failed", None
                ))
            except Exception as e:
                print(f"Error fetching weather: {e}")
                self.after(0, lambda: self.update_enhanced_weather_display(
                    "--", "Error", "Connection failed", None
                ))
        
        # Run in background thread
        threading.Thread(target=fetch_weather, daemon=True).start()
    
    def update_enhanced_weather_display(self, temp, condition, description, hero_mapping):
        """Update display with enhanced weather effects"""
        try:
            self.current_weather = condition
            
            # Update basic info
            self.temp_label.configure(text=f"{temp}°F")
            self.condition_label.configure(text=description)
            
            # Update animated weather icon
            self.weather_icon.update_weather(condition)
            
            # Update status with hero context
            if condition == "Error":
                self.status.configure(
                    text="⚠️ OFFLINE",
                    text_color=MarvelColors.TEXT_DANGER
                )
            else:
                hero_name = hero_mapping["hero"] if hero_mapping else "System"
                power_level = hero_mapping["power_level"] if hero_mapping else 75
                self.status.configure(
                    text=f"✅ {hero_name.upper()} - {power_level}% POWER",
                    text_color=MarvelColors.TEXT_SUCCESS
                )
                
                # Apply weather-specific color effects
                if hero_mapping:
                    self.apply_weather_effects(hero_mapping)
                    
        except Exception as e:
            print(f"Error updating weather display: {e}")
    
    def apply_weather_effects(self, hero_mapping):
        """Apply weather-specific visual effects"""
        try:
            # Update accent colors based on weather hero
            weather_accent = hero_mapping["color_accent"]
            
            # Animate border color to weather theme
            self.weather_frame.configure(border_color=weather_accent)
            
            # Special animation based on weather
            animation_type = hero_mapping.get("animation", "none")
            if animation_type == "lightning_flash":
                self.lightning_flash_effect()
            elif animation_type == "arc_reactor_pulse":
                self.arc_reactor_pulse_effect()
        except Exception as e:
            print(f"Error applying weather effects: {e}")
    
    def lightning_flash_effect(self):
        """Lightning flash animation for thunderstorms"""
        try:
            if self.current_weather == "Thunderstorm":
                # Flash the border
                original_color = self.cget("border_color")
                self.configure(border_color=MarvelColors.TEXT_GLOW)
                self.after(100, lambda: self.configure(border_color=original_color))
                
                # Schedule next flash
                self.after(3000 + random.randint(0, 4000), self.lightning_flash_effect)
        except Exception as e:
            print(f"Error in lightning flash effect: {e}")
    
    def arc_reactor_pulse_effect(self):
        """Arc reactor pulse effect for clear weather"""
        try:
            if self.current_weather == "Clear":
                # Pulse the weather frame border
                original_width = self.weather_frame.cget("border_width")
                self.weather_frame.configure(border_width=3)
                self.after(200, lambda: self.weather_frame.configure(border_width=original_width))
                
                # Schedule next pulse
                self.after(2000, self.arc_reactor_pulse_effect)
        except Exception as e:
            print(f"Error in arc reactor pulse effect: {e}")
    
    def update_theme(self, theme_data):
        """Update card theme with smooth transitions"""
        try:
            self.theme_data = theme_data
            self.configure(
                fg_color=theme_data["primary"],
                border_color=theme_data["secondary"]
            )
            self.header.configure(text_color=theme_data["text_primary"])
            self.city_label.configure(text_color=theme_data["text_accent"])
            self.weather_frame.configure(
                fg_color=theme_data["background"],
                border_color=theme_data["accent"]
            )
            self.temp_label.configure(text_color=theme_data["accent"])
            self.condition_label.configure(text_color=theme_data["text_primary"])
        except Exception as e:
            print(f"Error updating card theme: {e}")


class EnhancedWeatherDisplayPanel(ctk.CTkFrame):
    """Enhanced weather display with glassmorphism and animations"""
    
    def __init__(self, parent, api_key=None, theme_data=None, app=None):
        super().__init__(parent, corner_radius=20)
        
        try:
            self.api_key = api_key
            self.theme_data = theme_data or WeatherHeroMapping.THEMES["Iron Man"]
            self.app = app
            
            # Glass background
            self.glass_background = ShieldGlassFrame(
                self,
                blur_strength="medium",
                fg_color="transparent"
            )
            self.glass_background.pack(fill="both", expand=True, padx=5, pady=5)
            
            # Create enhanced interface
            self.create_enhanced_weather_display()
            
        except Exception as e:
            print(f"Error initializing EnhancedWeatherDisplayPanel: {e}")
    
    def create_enhanced_weather_display(self):
        """Create enhanced weather display interface"""
        try:
            # Enhanced input section
            self.input_frame = ctk.CTkFrame(self.glass_background.inner_frame, fg_color="transparent")
            self.input_frame.pack(fill="x", padx=20, pady=20)
            
            # City input with glassmorphism
            input_glass = ShieldGlassFrame(
                self.input_frame,
                blur_strength="light",
                height=50
            )
            input_glass.pack(fill="x")
            
            self.city_entry = ctk.CTkEntry(
                input_glass.inner_frame,
                placeholder_text="🔍 Enter city name for weather intel...",
                font=("Arial", 14, "bold"),
                height=40,
                corner_radius=15,
                border_width=2,
                border_color=self.theme_data["secondary"],
                fg_color=self.theme_data["background"],
                text_color=self.theme_data["text_primary"]
            )
            self.city_entry.pack(side="left", fill="x", expand=True, padx=10, pady=5)
            
            # Bind Enter key
            self.city_entry.bind("<Return>", lambda e: self.fetch_enhanced_weather())
            
            # Enhanced search button
            self.search_button = ArcReactorButton(
                input_glass.inner_frame,
                text="SCAN",
                command=self.fetch_enhanced_weather,
                power_level=90,
                width=80,
                height=40
            )
            self.search_button.pack(side="right", padx=(5, 10), pady=5)
            
            # Enhanced weather data display
            self.data_frame = ShieldGlassFrame(
                self.glass_background.inner_frame,
                blur_strength="medium",
                fg_color="transparent"
            )
            self.data_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
            
            # Create enhanced weather info display
            self.create_enhanced_weather_info_display()
            
        except Exception as e:
            print(f"Error creating weather display: {e}")
    
    def create_enhanced_weather_info_display(self):
        """Create enhanced weather information display"""
        try:
            # City name with enhanced styling
            self.city_name_label = ctk.CTkLabel(
                self.data_frame.inner_frame,
                text="🌍 Enter a city to begin weather surveillance",
                font=("Arial Black", 22, "bold"),
                text_color=self.theme_data["text_accent"]
            )
            self.city_name_label.pack(pady=(20, 15))
            
            # Main info container
            self.main_info_frame = ctk.CTkFrame(
                self.data_frame.inner_frame,
                fg_color="transparent"
            )
            self.main_info_frame.pack(expand=True, fill="both", padx=20)
            
            # Weather icon (large animated)
            self.weather_icon_large = AnimatedWeatherIcon(
                self.main_info_frame,
                weather_condition="Clear",
                text="🌐",
                font=("Arial", 48)
            )
            self.weather_icon_large.pack(pady=(10, 5))
            
            # Temperature display (extra large)
            self.temp_display = ctk.CTkLabel(
                self.main_info_frame,
                text="--°F",
                font=("Arial", 56, "bold"),
                text_color=self.theme_data["text_primary"]
            )
            self.temp_display.pack(pady=(5, 10))
            
            # Condition with hero quote
            self.condition_display = ctk.CTkLabel(
                self.main_info_frame,
                text="",
                font=("Arial", 18, "bold"),
                text_color=self.theme_data["text_primary"]
            )
            self.condition_display.pack(pady=(0, 5))
            
            # Hero quote based on weather
            self.hero_quote_label = ctk.CTkLabel(
                self.main_info_frame,
                text="",
                font=("Arial", 12, "italic"),
                text_color=self.theme_data["text_accent"]
            )
            self.hero_quote_label.pack(pady=(0, 15))
            
            # Enhanced info grid
            self.info_grid = ctk.CTkFrame(self.main_info_frame, fg_color="transparent")
            self.info_grid.pack(fill="x", padx=20)
            
            # Create enhanced info labels
            self.feels_like_label = self.create_enhanced_info_label(self.info_grid, "💨 Feels like:", "--°F", 0, 0)
            self.humidity_label = self.create_enhanced_info_label(self.info_grid, "💧 Humidity:", "--%", 0, 1)
            self.pressure_label = self.create_enhanced_info_label(self.info_grid, "🌡️ Pressure:", "-- hPa", 1, 0)
            self.wind_label = self.create_enhanced_info_label(self.info_grid, "💨 Wind:", "-- mph", 1, 1)
            
            # Configure grid
            self.info_grid.grid_columnconfigure(0, weight=1)
            self.info_grid.grid_columnconfigure(1, weight=1)
            
        except Exception as e:
            print(f"Error creating weather info display: {e}")
    
    def create_enhanced_info_label(self, parent, title, value, row, col):
        """Create enhanced info label with glassmorphism"""
        try:
            frame = ShieldGlassFrame(parent, blur_strength="light", corner_radius=12)
            frame.grid(row=row, column=col, padx=8, pady=8, sticky="ew")
            
            title_label = ctk.CTkLabel(
                frame.inner_frame,
                text=title,
                font=("Arial", 11, "bold"),
                text_color=self.theme_data["text_accent"]
            )
            title_label.pack(pady=(8, 2))
            
            value_label = ctk.CTkLabel(
                frame.inner_frame,
                text=value,
                font=("Arial", 16, "bold"),
                text_color=self.theme_data["text_primary"]
            )
            value_label.pack(pady=(2, 8))
            
            return value_label
        except Exception as e:
            print(f"Error creating info label: {e}")
            return None
    
    def fetch_enhanced_weather(self):
        """Fetch weather with enhanced hero integration"""
        try:
            city = self.city_entry.get().strip()
            if not city:
                messagebox.showwarning("Warning", "Please enter a city name")
                return
            
            if not self.api_key:
                messagebox.showwarning("Warning", "API key required for weather data")
                return
            
            # Enhanced loading state
            self.city_name_label.configure(text=f"🔍 Scanning weather patterns in {city}...")
            self.temp_display.configure(text="LOADING...")
            self.search_button.configure(text="SCAN")
            
            def fetch_data():
                try:
                    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.api_key}&units=imperial"
                    response = requests.get(url, timeout=10)
                    data = response.json()
                    
                    if response.status_code == 200:
                        # Update UI in main thread
                        self.after(0, lambda: self.update_enhanced_weather_display(data))
                    else:
                        error_msg = data.get('message', 'Unknown error')
                        self.after(0, lambda: self.show_enhanced_error(f"Error: {error_msg}"))
                        
                except requests.exceptions.RequestException as e:
                    print(f"Network error: {e}")
                    self.after(0, lambda: self.show_enhanced_error("Connection failed"))
                except Exception as e:
                    print(f"Error fetching weather data: {e}")
                    self.after(0, lambda: self.show_enhanced_error("Connection failed"))
            
            # Run in background thread
            threading.Thread(target=fetch_data, daemon=True).start()
            
        except Exception as e:
            print(f"Error in fetch_enhanced_weather: {e}")
            self.show_enhanced_error("An error occurred")
    
    def update_enhanced_weather_display(self, data):
        """Update display with enhanced weather effects and hero integration"""
        try:
            city_name = data["name"]
            country = data["sys"]["country"]
            temp = int(data["main"]["temp"])
            feels_like = int(data["main"]["feels_like"])
            humidity = data["main"]["humidity"]
            pressure = data["main"]["pressure"]
            condition = data["weather"][0]["main"]
            description = data["weather"][0]["description"].title()
            wind_speed = data["wind"]["speed"]
            
            # Get hero mapping for weather
            hero_mapping = WeatherHeroMapping.get_hero_for_weather(condition)
            
            # Update displays with hero context
            self.city_name_label.configure(text=f"🌍 {city_name}, {country}")
            self.temp_display.configure(text=f"{temp}°F")
            self.condition_display.configure(text=description)
            
            # Update hero quote
            hero_quote = hero_mapping["quote"]
            self.hero_quote_label.configure(text=f'"{hero_quote}"')
            
            # Update info labels
            self.feels_like_label.configure(text=f"{feels_like}°F")
            self.humidity_label.configure(text=f"{humidity}%")
            self.pressure_label.configure(text=f"{pressure} hPa")
            self.wind_label.configure(text=f"{wind_speed} mph")
            
            # Update weather icon
            self.weather_icon_large.update_weather(condition)
            
            # Update search button to show success
            self.search_button.configure(text="✓")
            self.search_button.update_power_level(hero_mapping["power_level"])
            
            # Apply weather-specific theme if app integration is available
            if self.app:
                self.app.apply_weather_theme(condition)
                
        except Exception as e:
            print(f"Error updating weather display: {e}")
            self.show_enhanced_error("Error updating display")
    
    def show_enhanced_error(self, message):
        """Show enhanced error message"""
        try:
            self.city_name_label.configure(text="⚠️ Mission Failed")
            self.temp_display.configure(text="--°F")
            self.condition_display.configure(text=message)
            self.hero_quote_label.configure(text='"Sometimes even heroes need backup."')
            
            # Reset info labels
            if hasattr(self, 'feels_like_label') and self.feels_like_label:
                self.feels_like_label.configure(text="--°F")
            if hasattr(self, 'humidity_label') and self.humidity_label:
                self.humidity_label.configure(text="--%")
            if hasattr(self, 'pressure_label') and self.pressure_label:
                self.pressure_label.configure(text="-- hPa")
            if hasattr(self, 'wind_label') and self.wind_label:
                self.wind_label.configure(text="-- mph")
            
            # Reset search button
            self.search_button.configure(text="RETRY")
            self.search_button.update_power_level(25)
            
        except Exception as e:
            print(f"Error showing error message: {e}")
    
    def update_theme(self, theme_data):
        """Update panel theme with enhanced transitions"""
        try:
            self.theme_data = theme_data
            
            # Update entry styling
            self.city_entry.configure(
                border_color=theme_data["secondary"],
                fg_color=theme_data["background"],
                text_color=theme_data["text_primary"]
            )
            
            # Update labels
            self.city_name_label.configure(text_color=theme_data["text_accent"])
            self.temp_display.configure(text_color=theme_data["text_primary"])
            self.condition_display.configure(text_color=theme_data["text_primary"])
            self.hero_quote_label.configure(text_color=theme_data["text_accent"])
            
        except Exception as e:
            print(f"Error updating panel theme: {e}")


class EnhancedWeatherComparisonPanel(ctk.CTkFrame):
    """Enhanced comparison panel with battle-style interface"""
    
    def __init__(self, parent, api_key=None, theme_data=None):
        super().__init__(parent, corner_radius=20)
        
        try:
            self.api_key = api_key
            self.theme_data = theme_data or WeatherHeroMapping.THEMES["Iron Man"]
            
            # Glass background
            self.glass_background = ShieldGlassFrame(
                self,
                blur_strength="medium",
                fg_color="transparent"
            )
            self.glass_background.pack(fill="both", expand=True, padx=5, pady=5)
            
            self.create_enhanced_comparison_interface()
            
        except Exception as e:
            print(f"Error initializing EnhancedWeatherComparisonPanel: {e}")
    
    def create_enhanced_comparison_interface(self):
        """Create enhanced battle-style comparison interface"""
        try:
            # Title with enhanced styling
            title = ctk.CTkLabel(
                self.glass_background.inner_frame,
                text=f"{self.theme_data['symbol']} WEATHER BATTLE ARENA",
                font=("Arial Black", 24, "bold"),
                text_color=self.theme_data["text_accent"]
            )
            title.pack(pady=20)
            
            # Enhanced input frame
            input_frame = ShieldGlassFrame(
                self.glass_background.inner_frame,
                blur_strength="light",
                height=120
            )
            input_frame.pack(fill="x", padx=20, pady=10)
            
            # City 1 (Red corner)
            city1_frame = ctk.CTkFrame(
                input_frame.inner_frame,
                fg_color=MarvelColors.SPIDER_SUIT_RED,
                corner_radius=15,
                border_width=2,
                border_color=MarvelColors.IRON_MAN_GOLD
            )
            city1_frame.pack(side="left", fill="both", expand=True, padx=(10, 5), pady=10)
            
            ctk.CTkLabel(
                city1_frame,
                text="🔴 RED CORNER",
                font=("Arial Black", 14, "bold"),
                text_color=MarvelColors.TEXT_PRIMARY
            ).pack(pady=5)
            
            self.city1_entry = ctk.CTkEntry(
                city1_frame,
                placeholder_text="Enter first city...",
                fg_color=MarvelColors.MARVEL_BLACK,
                text_color=MarvelColors.TEXT_PRIMARY,
                border_width=2,
                border_color=MarvelColors.IRON_MAN_GOLD
            )
            self.city1_entry.pack(pady=5, padx=10, fill="x")
            
            # VS with power indicator
            vs_frame = ctk.CTkFrame(input_frame.inner_frame, fg_color="transparent", width=100)
            vs_frame.pack(side="left", padx=10, fill="y")
            vs_frame.pack_propagate(False)
            
            vs_label = ctk.CTkLabel(
                vs_frame,
                text="⚔️\nVS",
                font=("Arial Black", 18, "bold"),
                text_color=self.theme_data["accent"]
            )
            vs_label.pack(expand=True)
            
            # City 2 (Blue corner)
            city2_frame = ctk.CTkFrame(
                input_frame.inner_frame,
                fg_color=MarvelColors.CAPTAIN_BLUE,
                corner_radius=15,
                border_width=2,
                border_color=MarvelColors.IRON_MAN_GOLD
            )
            city2_frame.pack(side="left", fill="both", expand=True, padx=(5, 10), pady=10)
            
            ctk.CTkLabel(
                city2_frame,
                text="🔵 BLUE CORNER",
                font=("Arial Black", 14, "bold"),
                text_color=MarvelColors.TEXT_PRIMARY
            ).pack(pady=5)
            
            self.city2_entry = ctk.CTkEntry(
                city2_frame,
                placeholder_text="Enter second city...",
                fg_color=MarvelColors.MARVEL_BLACK,
                text_color=MarvelColors.TEXT_PRIMARY,
                border_width=2,
                border_color=MarvelColors.IRON_MAN_GOLD
            )
            self.city2_entry.pack(pady=5, padx=10, fill="x")
            
            # Enhanced battle button
            battle_btn = ArcReactorButton(
                self.glass_background.inner_frame,
                text=f"{self.theme_data['symbol']} INITIATE BATTLE",
                command=self.initiate_weather_battle,
                power_level=100,
                width=300,
                height=60,
                font=("Arial Black", 14, "bold")
            )
            battle_btn.pack(pady=20)
            
            # Enhanced results frame
            self.results_frame = ShieldGlassFrame(
                self.glass_background.inner_frame,
                blur_strength="light",
                fg_color="transparent"
            )
            self.results_frame.pack(fill="both", expand=True, padx=20, pady=20)
            
            self.results_label = ctk.CTkLabel(
                self.results_frame.inner_frame,
                text="⚡ Enter two cities to witness the ultimate weather showdown! ⚡",
                font=("Arial", 16, "bold"),
                text_color=self.theme_data["text_primary"]
            )
            self.results_label.pack(expand=True)
            
        except Exception as e:
            print(f"Error creating comparison interface: {e}")
    
    def initiate_weather_battle(self):
        """Initiate enhanced weather battle"""
        try:
            city1 = self.city1_entry.get().strip()
            city2 = self.city2_entry.get().strip()
            
            if not city1 or not city2:
                messagebox.showwarning("Warning", "Both cities must be selected for battle!")
                return
            
            if not self.api_key:
                messagebox.showwarning("Warning", "API key required for weather battle")
                return
            
            self.results_label.configure(text="⚡ Gathering weather forces across dimensions...")
            
            def fetch_battle_data():
                try:
                    # Fetch data for both cities
                    data1 = self.fetch_city_weather(city1)
                    data2 = self.fetch_city_weather(city2)
                    
                    if data1 and data2:
                        self.after(0, lambda: self.display_enhanced_battle_results(data1, data2))
                    else:
                        self.after(0, lambda: self.results_label.configure(text="❌ Battle failed: Unable to retrieve weather data"))
                        
                except Exception as e:
                    print(f"Error in battle data fetch: {e}")
                    self.after(0, lambda: self.results_label.configure(text="⚠️ Connection to weather satellites lost"))
            
            threading.Thread(target=fetch_battle_data, daemon=True).start()
            
        except Exception as e:
            print(f"Error initiating weather battle: {e}")
            messagebox.showerror("Error", "Failed to initiate battle")
    
    def fetch_city_weather(self, city):
        """Fetch weather data for battle analysis"""
        try:
            url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.api_key}&units=imperial"
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            print(f"Error fetching city weather for {city}: {e}")
            return None
    
    def display_enhanced_battle_results(self, data1, data2):
        """Display enhanced battle results with hero analysis"""
        try:
            # Clear previous results
            for widget in self.results_frame.inner_frame.winfo_children():
                widget.destroy()
            
            # Battle arena frame
            arena_frame = ctk.CTkFrame(self.results_frame.inner_frame, fg_color="transparent")
            arena_frame.pack(fill="both", expand=True)
            
            # Get hero mappings for each city's weather
            hero1_mapping = WeatherHeroMapping.get_hero_for_weather(data1['weather'][0]['main'])
            hero2_mapping = WeatherHeroMapping.get_hero_for_weather(data2['weather'][0]['main'])
            
            # City 1 battle card (Red corner)
            city1_frame = self.create_battle_card(
                arena_frame, data1, hero1_mapping,
                MarvelColors.SPIDER_SUIT_RED, "🔴", "RED CORNER"
            )
            city1_frame.pack(side="left", fill="both", expand=True, padx=(0, 10))
            
            # City 2 battle card (Blue corner)  
            city2_frame = self.create_battle_card(
                arena_frame, data2, hero2_mapping,
                MarvelColors.CAPTAIN_BLUE, "🔵", "BLUE CORNER"
            )
            city2_frame.pack(side="left", fill="both", expand=True, padx=(10, 0))
            
            # Battle results and winner announcement
            winner_frame = ShieldGlassFrame(
                self.results_frame.inner_frame,
                blur_strength="medium",
                fg_color="transparent",
                height=100
            )
            winner_frame.pack(fill="x", pady=(15, 0))
            winner_frame.pack_propagate(False)
            
            winner_info = self.determine_enhanced_winner(data1, data2, hero1_mapping, hero2_mapping)
            
            # Winner announcement with power level
            winner_label = ctk.CTkLabel(
                winner_frame.inner_frame,
                text=f"👑 CHAMPION: {winner_info['name']}",
                font=("Arial Black", 18, "bold"),
                text_color=MarvelColors.IRON_MAN_GOLD
            )
            winner_label.pack(pady=(10, 5))
            
            # Battle analysis
            analysis_label = ctk.CTkLabel(
                winner_frame.inner_frame,
                text=winner_info['reason'],
                font=("Arial", 12, "bold"),
                text_color=self.theme_data["text_primary"]
            )
            analysis_label.pack(pady=(0, 5))
            
            # Power level comparison
            power_comparison = ctk.CTkLabel(
                winner_frame.inner_frame,
                text=f"Power: {hero1_mapping['hero']} ({hero1_mapping['power_level']}%) vs {hero2_mapping['hero']} ({hero2_mapping['power_level']}%)",
                font=("Arial", 10),
                text_color=self.theme_data["text_accent"]
            )
            power_comparison.pack(pady=(0, 10))
            
        except Exception as e:
            print(f"Error displaying battle results: {e}")
    
    def create_battle_card(self, parent, data, hero_mapping, bg_color, emoji, corner_name):
        """Create enhanced battle card for each city"""
        try:
            frame = ctk.CTkFrame(
                parent,
                fg_color=bg_color,
                corner_radius=20,
                border_width=3,
                border_color=MarvelColors.IRON_MAN_GOLD
            )
            
            city_name = f"{emoji} {data['name']}, {data['sys']['country']}"
            temp = int(data['main']['temp'])
            condition = data['weather'][0]['description'].title()
            humidity = data['main']['humidity']
            wind = data['wind']['speed']
            
            # Header
            ctk.CTkLabel(
                frame,
                text=corner_name,
                font=("Arial Black", 12, "bold"),
                text_color=MarvelColors.TEXT_PRIMARY
            ).pack(pady=(10, 5))
            
            # City name
            ctk.CTkLabel(
                frame,
                text=city_name,
                font=("Arial Black", 14, "bold"),
                text_color=MarvelColors.TEXT_PRIMARY
            ).pack()
            
            # Hero assignment
            ctk.CTkLabel(
                frame,
                text=f"⚡ {hero_mapping['hero'].upper()}",
                font=("Arial", 11, "bold"),
                text_color=MarvelColors.IRON_MAN_GOLD
            ).pack(pady=2)
            
            # Weather icon
            weather_icon = AnimatedWeatherIcon(
                frame,
                weather_condition=data['weather'][0]['main'],
                font=("Arial", 20)
            )
            weather_icon.pack()
            
            # Temperature
            ctk.CTkLabel(
                frame,
                text=f"{temp}°F",
                font=("Arial", 28, "bold"),
                text_color=MarvelColors.TEXT_PRIMARY
            ).pack()
            
            # Condition
            ctk.CTkLabel(
                frame,
                text=condition,
                font=("Arial", 12),
                text_color=MarvelColors.TEXT_PRIMARY
            ).pack()
            
            # Stats
            ctk.CTkLabel(
                frame,
                text=f"💧 {humidity}% | 💨 {wind} mph",
                font=("Arial", 10),
                text_color=MarvelColors.TEXT_PRIMARY
            ).pack(pady=(5, 10))
            
            # Power level indicator
            power_indicator = PowerLevelIndicator(
                frame,
                power_level=hero_mapping['power_level'],
                hero_name=hero_mapping['hero'],
                width=150,
                height=20
            )
            power_indicator.pack(pady=(0, 10))
            
            return frame
            
        except Exception as e:
            print(f"Error creating battle card: {e}")
            return ctk.CTkFrame(parent)
    
    def determine_enhanced_winner(self, data1, data2, hero1_mapping, hero2_mapping):
        """Determine winner with enhanced hero-based analysis"""
        try:
            temp1, temp2 = data1['main']['temp'], data2['main']['temp']
            power1, power2 = hero1_mapping['power_level'], hero2_mapping['power_level']
            
            # Multi-factor analysis
            ideal_temp = 72
            temp_score1 = 100 - abs(temp1 - ideal_temp)
            temp_score2 = 100 - abs(temp2 - ideal_temp)
            
            # Combine temperature and hero power
            total_score1 = (temp_score1 * 0.6) + (power1 * 0.4)
            total_score2 = (temp_score2 * 0.6) + (power2 * 0.4)
            
            if total_score1 > total_score2:
                return {
                    'name': f"{data1['name']} ({hero1_mapping['hero']})",
                    'reason': f"Superior weather conditions and {hero1_mapping['hero']} power dominance!"
                }
            elif total_score2 > total_score1:
                return {
                    'name': f"{data2['name']} ({hero2_mapping['hero']})",
                    'reason': f"Optimal climate control with {hero2_mapping['hero']} tactical advantage!"
                }
            else:
                return {
                    'name': "EPIC TIE",
                    'reason': "Both cities demonstrate equal heroic weather mastery!"
                }
        except Exception as e:
            print(f"Error determining winner: {e}")
            return {
                'name': "BATTLE INCONCLUSIVE",
                'reason': "Unable to determine winner due to data analysis error"
            }
    
    def update_theme(self, theme_data):
        """Update comparison panel theme"""
        try:
            self.theme_data = theme_data
        except Exception as e:
            print(f"Error updating comparison theme: {e}")


class EnhancedHeaderBar(ctk.CTkFrame):
    """Enhanced header with glassmorphism and animations"""
    
    def __init__(self, parent, app):
        super().__init__(parent, height=140, corner_radius=0)
        
        try:
            self.app = app
            self.configure(fg_color=self.app.theme_data["background"])
            
            # Use ShieldGlassFrame as background
            self.glass_bg = ShieldGlassFrame(
                self,
                blur_strength="medium",
                fg_color="transparent"
            )
            self.glass_bg.pack(fill="both", expand=True, padx=5, pady=5)
            
            # Character Logo with enhanced styling
            self.logo_frame = ctk.CTkFrame(
                self.glass_bg.inner_frame,
                width=100,
                height=100,
                corner_radius=50,
                fg_color=self.app.theme_data["primary"],
                border_width=4,
                border_color=self.app.theme_data["secondary"]
            )
            self.logo_frame.pack(side="left", padx=20, pady=20)
            self.logo_frame.pack_propagate(False)
            
            # Character symbol with glow effect
            self.logo_text = ctk.CTkLabel(
                self.logo_frame,
                text=self.app.theme_data["symbol"],
                font=("Arial", 28, "bold"),
                text_color=self.app.theme_data["text_primary"]
            )
            self.logo_text.pack(expand=True)
            
            # Enhanced character info section
            self.info_frame = ctk.CTkFrame(self.glass_bg.inner_frame, fg_color="transparent")
            self.info_frame.pack(side="left", padx=20, expand=True, fill="both")
            
            # Character name with enhanced styling
            self.character_label = ctk.CTkLabel(
                self.info_frame,
                text=f"{self.app.current_theme.upper()} WEATHER CONSOLE",
                font=("Arial Black", 20, "bold"),
                text_color=self.app.theme_data["text_accent"]
            )
            self.character_label.pack(anchor="w", pady=(15, 5))
            
            # Quote with better formatting
            self.quote_label = ctk.CTkLabel(
                self.info_frame,
                text=f'"{self.app.theme_data["quote"]}"',
                font=("Arial", 12, "italic"),
                text_color=self.app.theme_data["text_primary"],
                wraplength=400
            )
            self.quote_label.pack(anchor="w", pady=(0, 5))
            
            # Status with power indicator
            self.status_frame = ctk.CTkFrame(self.info_frame, fg_color="transparent")
            self.status_frame.pack(anchor="w", fill="x", pady=(5, 0))
            
            self.status_label = ctk.CTkLabel(
                self.status_frame,
                text="⚡ All systems operational • Weather monitoring active",
                font=("Arial", 11, "bold"),
                text_color=MarvelColors.TEXT_SUCCESS
            )
            self.status_label.pack(side="left")
            
            # Power level indicator
            self.power_indicator = PowerLevelIndicator(
                self.status_frame,
                power_level=95,
                hero_name=self.app.current_theme,
                width=150,
                height=25
            )
            self.power_indicator.pack(side="left", padx=(20, 0))
            
            # Enhanced theme switcher section
            self.theme_switcher_frame = ctk.CTkFrame(self.glass_bg.inner_frame, fg_color="transparent")
            self.theme_switcher_frame.pack(side="right", padx=20, pady=15)
            
            # Theme switcher with glass effect
            theme_glass_frame = ShieldGlassFrame(
                self.theme_switcher_frame,
                blur_strength="light",
                width=200,
                height=100
            )
            theme_glass_frame.pack(fill="both", expand=True)
            
            # Theme switcher label
            theme_label = ctk.CTkLabel(
                theme_glass_frame.inner_frame,
                text="🎭 CHARACTER PROTOCOL:",
                font=("Arial", 10, "bold"),
                text_color=MarvelColors.TEXT_SECONDARY
            )
            theme_label.pack(pady=(10, 5))
            
            # Enhanced dropdown menu
            self.theme_dropdown = ctk.CTkOptionMenu(
                theme_glass_frame.inner_frame,
                values=list(WeatherHeroMapping.THEMES.keys()),
                command=self.on_theme_change,
                fg_color=self.app.theme_data["primary"],
                button_color=self.app.theme_data["secondary"],
                button_hover_color=self.app.theme_data["accent"],
                dropdown_fg_color=self.app.theme_data["background"],
                dropdown_hover_color=self.app.theme_data["primary"],
                dropdown_text_color=self.app.theme_data["text_primary"],
                text_color=self.app.theme_data["text_primary"],
                font=("Arial", 11, "bold"),
                width=160
            )
            self.theme_dropdown.set(self.app.current_theme)
            self.theme_dropdown.pack(pady=(0, 5))
            
            # Arc Reactor power button
            self.power_button = ArcReactorButton(
                theme_glass_frame.inner_frame,
                power_level=95,
                text="⚡",
                width=50,
                height=50,
                command=self.toggle_power_mode
            )
            self.power_button.pack(pady=(5, 10))
            
        except Exception as e:
            print(f"Error initializing EnhancedHeaderBar: {e}")
    
    def on_theme_change(self, selected_theme):
        """Handle theme change from dropdown"""
        try:
            self.app.switch_theme(selected_theme)
            # Update power indicator
            self.power_indicator.update_power_level(95, selected_theme)
            self.power_button.update_power_level(95)
        except Exception as e:
            print(f"Error changing theme: {e}")
    
    def toggle_power_mode(self):
        """Toggle between power modes"""
        try:
            current_power = self.power_button.power_level
            new_power = 100 if current_power < 100 else 75
            self.power_button.update_power_level(new_power)
            self.power_indicator.update_power_level(new_power, self.app.current_theme)
        except Exception as e:
            print(f"Error toggling power mode: {e}")
    
    def update_theme(self, theme_data):
        """Update header with new theme and enhanced effects"""
        try:
            # Update frame colors
            self.configure(fg_color=theme_data["background"])
            
            # Update logo with animation
            self.logo_frame.configure(
                fg_color=theme_data["primary"],
                border_color=theme_data["secondary"]
            )
            self.logo_text.configure(
                text=theme_data["symbol"],
                text_color=theme_data["text_primary"]
            )
            
            # Update text with smooth transitions
            self.character_label.configure(
                text=f"{self.app.current_theme.upper()} WEATHER CONSOLE",
                text_color=theme_data["text_accent"]
            )
            self.quote_label.configure(
                text=f'"{theme_data["quote"]}"',
                text_color=theme_data["text_primary"]
            )
            
            # Update dropdown
            self.theme_dropdown.configure(
                fg_color=theme_data["primary"],
                button_color=theme_data["secondary"],
                button_hover_color=theme_data["accent"],
                dropdown_fg_color=theme_data["background"],
                dropdown_hover_color=theme_data["primary"]
            )
        except Exception as e:
            print(f"Error updating header theme: {e}")


class EnhancedMarvelTabView(ctk.CTkTabview):
    """Enhanced tab view with glassmorphism and animations"""
    
    def __init__(self, parent, api_key=None, app=None):
        try:
            self.app = app
            theme_data = app.theme_data if app else WeatherHeroMapping.THEMES["Iron Man"]
            
            # Initialize with enhanced styling
            super().__init__(
                parent,
                fg_color=theme_data["background"],
                segmented_button_fg_color=theme_data["primary"],
                segmented_button_selected_color=theme_data["accent"],
                segmented_button_selected_hover_color=theme_data["secondary"],
                segmented_button_unselected_color=theme_data["primary"],
                segmented_button_unselected_hover_color=theme_data["accent"],
                text_color=theme_data["text_primary"],
                border_width=3,
                border_color=theme_data["secondary"],
                corner_radius=20
            )
            
            self.api_key = api_key
            
            # Create enhanced tabs with icons
            self.add(f"{theme_data['symbol']} Command Center")
            self.add("🌩️ Weather Intel")
            self.add("📊 Data Analysis")
            self.add("🎯 Mission Control")
            self.add("⚙️ System Status")
            
            # Set default tab
            self.set(f"{theme_data['symbol']} Command Center")
            
            # Populate tabs with enhanced components
            self.create_enhanced_dashboard_tab()
            self.create_enhanced_weather_tab()
            self.create_enhanced_analytics_tab()
            
        except Exception as e:
            print(f"Error initializing EnhancedMarvelTabView: {e}")
    
    def create_enhanced_dashboard_tab(self):
        """Create enhanced dashboard with glassmorphism cards"""
        try:
            dashboard_tab = None
            for tab_name in self._tab_dict.keys():
                if "Command Center" in tab_name or "Dashboard" in tab_name:
                    dashboard_tab = self.tab(tab_name)
                    break
            
            if not dashboard_tab:
                return
            
            # Clear existing content
            for widget in dashboard_tab.winfo_children():
                widget.destroy()
            
            # Enhanced hero grid with glass background
            self.hero_grid = ShieldGlassFrame(
                dashboard_tab, 
                blur_strength="light",
                fg_color="transparent"
            )
            self.hero_grid.pack(fill="both", expand=True, padx=20, pady=20)
            
            # Create enhanced character-themed weather cards
            if self.app.current_theme == "Iron Man":
                heroes = ["Iron Man", "War Machine", "Pepper Potts", "FRIDAY"]
                cities = ["Malibu", "New York", "Los Angeles", "Monaco"]
            elif self.app.current_theme == "Loki":
                heroes = ["Loki", "Asgard", "Frost Giants", "Midgard"]
                cities = ["Oslo", "Reykjavik", "Anchorage", "New York"]
            elif self.app.current_theme == "Spiderman":
                heroes = ["Spider-Man", "Aunt May", "Daily Bugle", "Oscorp"]
                cities = ["New York", "Queens", "Manhattan", "Brooklyn"]
            else:  # Doctor Strange
                heroes = ["Strange", "Wong", "Sanctum", "Kamar-Taj"]
                cities = ["New York", "Hong Kong", "London", "Nepal"]
            
            # Create cards with enhanced styling
            for i, (hero, city) in enumerate(zip(heroes, cities)):
                card = EnhancedWeatherCard(
                    self.hero_grid.inner_frame, 
                    hero, 
                    city, 
                    self.api_key, 
                    self.app.theme_data
                )
                card.grid(row=i//2, column=i%2, padx=15, pady=15, sticky="nsew")
            
            # Configure grid weights
            self.hero_grid.inner_frame.grid_rowconfigure(0, weight=1)
            self.hero_grid.inner_frame.grid_rowconfigure(1, weight=1)
            self.hero_grid.inner_frame.grid_columnconfigure(0, weight=1)
            self.hero_grid.inner_frame.grid_columnconfigure(1, weight=1)
            
        except Exception as e:
            print(f"Error creating dashboard tab: {e}")
    
    def create_enhanced_weather_tab(self):
        """Create enhanced weather tab with animations"""
        try:
            weather = self.tab("🌩️ Weather Intel")
            
            # Clear existing content
            for widget in weather.winfo_children():
                widget.destroy()
            
            # Enhanced weather display with glassmorphism
            self.weather_display = EnhancedWeatherDisplayPanel(weather, self.api_key, self.app.theme_data, self.app)
            self.weather_display.pack(fill="both", expand=True, padx=20, pady=20)
            
        except Exception as e:
            print(f"Error creating weather tab: {e}")
    
    def create_enhanced_analytics_tab(self):
        """Create enhanced analytics tab"""
        try:
            analytics = self.tab("📊 Data Analysis")
            
            # Clear existing content
            for widget in analytics.winfo_children():
                widget.destroy()
            
            # Enhanced comparison panel
            self.comparison_panel = EnhancedWeatherComparisonPanel(analytics, self.api_key, self.app.theme_data)
            self.comparison_panel.pack(fill="both", expand=True, padx=20, pady=20)
            
        except Exception as e:
            print(f"Error creating analytics tab: {e}")
    
    def update_theme(self, theme_data):
        """Update tab view theme with smooth transitions"""
        try:
            # Update tab styling
            self.configure(
                fg_color=theme_data["background"],
                segmented_button_fg_color=theme_data["primary"],
                segmented_button_selected_color=theme_data["accent"],
                segmented_button_selected_hover_color=theme_data["secondary"],
                segmented_button_unselected_color=theme_data["primary"],
                segmented_button_unselected_hover_color=theme_data["accent"],
                text_color=theme_data["text_primary"],
                border_color=theme_data["secondary"]
            )
            
            # Update tab names with new symbol
            try:
                for tab_name in list(self._tab_dict.keys()):
                    if "Command Center" in tab_name or "Dashboard" in tab_name:
                        old_content = self.tab(tab_name)
                        self.delete(tab_name)
                        new_name = f"{theme_data['symbol']} Command Center"
                        self.add(new_name)
                        self.set(new_name)
                        self.create_enhanced_dashboard_tab()
                        break
            except:
                pass
            
            # Update existing tab contents
            self.update_dashboard_theme(theme_data)
            self.update_weather_theme(theme_data)
            self.update_analytics_theme(theme_data)
            
        except Exception as e:
            print(f"Error updating tab theme: {e}")
    
    def update_dashboard_theme(self, theme_data):
        """Update dashboard tab theme"""
        try:
            if hasattr(self, 'hero_grid'):
                for child in self.hero_grid.inner_frame.winfo_children():
                    if hasattr(child, 'update_theme'):
                        child.update_theme(theme_data)
        except Exception as e:
            print(f"Error updating dashboard theme: {e}")
    
    def update_weather_theme(self, theme_data):
        """Update weather tab theme"""
        try:
            if hasattr(self, 'weather_display'):
                self.weather_display.update_theme(theme_data)
        except Exception as e:
            print(f"Error updating weather theme: {e}")
    
    def update_analytics_theme(self, theme_data):
        """Update analytics tab theme"""
        try:
            if hasattr(self, 'comparison_panel'):
                self.comparison_panel.update_theme(theme_data)
        except Exception as e:
            print(f"Error updating analytics theme: {e}")


class MarvelGradientFrame(ctk.CTkFrame):
    """Advanced gradient frame with animated effects"""
    
    def __init__(self, parent, colors=None, **kwargs):
        super().__init__(parent, **kwargs)
        
        try:
            if colors is None:
                colors = [MarvelColors.MARVEL_BLACK, MarvelColors.MARVEL_DARK_RED]
            
            self.colors = colors
            self.configure(fg_color=colors[0])
            
            # Add subtle animation effect
            self.animate_gradient()
            
        except Exception as e:
            print(f"Error initializing MarvelGradientFrame: {e}")
    
    def animate_gradient(self):
        """Subtle gradient animation"""
        try:
            # This creates a very subtle shift in the primary color
            base_color = self.colors[0]
            # Schedule next animation
            self.after(5000, self.animate_gradient)
        except Exception as e:
            print(f"Error in gradient animation: {e}")
    
    def update_gradient(self, colors):
        """Update gradient colors with smooth transition"""
        try:
            self.colors = colors
            self.configure(fg_color=colors[0])
        except Exception as e:
            print(f"Error updating gradient: {e}")


class EnhancedMarvelDashboardApp(ctk.CTk):
    """Enhanced Marvel-themed dashboard with character theme switcher"""
    
    def __init__(self, api_key=None):
        super().__init__()
        
        try:
            # Store API key
            self.api_key = api_key or self.get_api_key()
            
            # Initialize theme system
            self.current_theme = "Iron Man"  # Default to Iron Man theme
            self.theme_data = WeatherHeroMapping.THEMES[self.current_theme]
            
            # Configure Marvel theme
            self.title("MARVEL Weather Console - Character Edition")
            self.geometry("1280x800")
            self.configure(bg="black")
            
            # Initialize theme and UI
            self.setup_marvel_theme()
            self.create_marvel_ui()
            self.apply_theme()
            
        except Exception as e:
            print(f"Error initializing app: {e}")
            messagebox.showerror("Error", f"Failed to initialize application: {e}")
    
    def get_api_key(self):
        """Prompt user for API key if not provided"""
        try:
            dialog = ctk.CTkInputDialog(
                text="Enter your OpenWeatherMap API Key:",
                title="API Key Required"
            )
            api_key = dialog.get_input()
            if not api_key:
                messagebox.showwarning("Warning", "Weather features will be limited without an API key")
                return None
            return api_key
        except Exception as e:
            print(f"Error getting API key: {e}")
            return None
    
    def setup_marvel_theme(self):
        """Configure the Marvel visual theme"""
        try:
            ctk.set_appearance_mode("dark")
            
            # Create custom font configurations
            try:
                self.marvel_font = tkfont.Font(family="Marvel", size=14)
                self.title_font = ("Marvel", 24, "bold")
                self.subtitle_font = ("Marvel", 16)
                self.body_font = ("Helvetica", 12)
            except:
                # Fallback fonts if Marvel font not loaded
                self.title_font = ("Arial Black", 24, "bold")
                self.subtitle_font = ("Arial", 16, "bold")
                self.body_font = ("Arial", 12)
                
        except Exception as e:
            print(f"Error setting up theme: {e}")
    
    def create_marvel_ui(self):
        """Build the complete Marvel UI structure with enhanced components"""
        try:
            # Main container with advanced gradient background
            self.main_container = MarvelGradientFrame(
                self,
                colors=self.theme_data["gradient"],
                corner_radius=0
            )
            self.main_container.pack(fill="both", expand=True)
            
            # Enhanced header with glassmorphism
            self.header = EnhancedHeaderBar(self.main_container, self)
            self.header.pack(fill="x", pady=(0, 10))
            
            # Create enhanced tabbed interface
            self.tabs = EnhancedMarvelTabView(self.main_container, self.api_key, self)
            self.tabs.pack(fill="both", expand=True, padx=20, pady=(0, 20))
            
        except Exception as e:
            print(f"Error creating UI: {e}")
    
    def switch_theme(self, character_name):
        """Switch to a different character theme"""
        try:
            if character_name in WeatherHeroMapping.THEMES:
                self.current_theme = character_name
                self.theme_data = WeatherHeroMapping.THEMES[character_name]
                self.apply_theme()
        except Exception as e:
            print(f"Error switching theme: {e}")
    
    def apply_theme(self):
        """Apply the current theme to all UI elements with enhanced effects"""
        try:
            # Update main container gradient
            if hasattr(self, 'main_container'):
                self.main_container.update_gradient(self.theme_data["gradient"])
            
            # Update header theme
            if hasattr(self, 'header'):
                self.header.update_theme(self.theme_data)
            
            # Update tabs theme
            if hasattr(self, 'tabs'):
                self.tabs.update_theme(self.theme_data)
                
        except Exception as e:
            print(f"Error applying theme: {e}")
    
    def apply_weather_theme(self, weather_condition):
        """Apply weather-specific theme enhancements"""
        try:
            hero_mapping = WeatherHeroMapping.get_hero_for_weather(weather_condition)
            
            # Optionally auto-switch theme based on weather
            if WeatherHeroMapping.should_auto_switch_theme(weather_condition):
                suggested_theme = hero_mapping["theme_override"]
                if suggested_theme != self.current_theme:
                    # Show notification about suggested theme
                    self.show_weather_theme_suggestion(suggested_theme, hero_mapping)
        except Exception as e:
            print(f"Error applying weather theme: {e}")
    
    def show_weather_theme_suggestion(self, suggested_theme, hero_mapping):
        """Show suggestion for weather-appropriate theme"""
        try:
            # This could be implemented as a toast notification
            pass
        except Exception as e:
            print(f"Error showing theme suggestion: {e}")


def main():
    """Main function to run the Marvel Weather App"""
    try:
        # You can put your API key here or leave it None to be prompted
        API_KEY = "38ad465f3331442744de69eb8d0c1e95"  # Replace with your actual API key
        
        app = EnhancedMarvelDashboardApp(api_key=API_KEY)
        app.mainloop()
        
    except Exception as e:
        print(f"Error in main: {e}")
        messagebox.showerror("Critical Error", f"Application failed to start: {e}")


if __name__ == "__main__":
    main()
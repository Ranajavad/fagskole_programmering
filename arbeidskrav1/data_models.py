
from dataclasses import dataclass
from typing import Any


@dataclass
class GeoData:

    city: str
    lat: float
    lon: float

    @classmethod
    def from_api(cls, rec: dict[str, Any]) -> "GeoData":

        try:
            city = rec["name"]
            lat = float(rec["lat"])
            lon = float(rec["lon"])

        except (KeyError, TypeError, ValueError) as error:
            raise ValueError(
                "The geocoding API returned invalid location data."
            ) from error

        if not city:
            raise ValueError("The API did not return a city name.")

        if not (-90 <= lat <= 90) or not (-180 <= lon <= 180):
            raise ValueError("The API returned invalid coordinates.")

        return cls(
            city=city,
            lat=lat,
            lon=lon
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "city": self.city,
            "lat": self.lat,
            "lon": self.lon
        }


@dataclass
class SunData:

    date: str
    sunrise: str
    sunset: str
    day_length: int
    moon_phase: str
    moon_illumination: float
    moonrise: str
    moonset: str

    @classmethod
    def from_api(cls, rec: dict[str, Any]) -> "SunData":
        try:
            date = rec["date"]
            sunrise = rec["sunrise"]
            sunset = rec["sunset"]
            day_length = int(rec["day_length"])

            moon_phase = rec.get("moon_phase", "Not available")
            moon_illumination = float(
                rec.get("moon_illumination", 0.0)
            )
            moonrise = rec.get("moonrise", "Not available")
            moonset = rec.get("moonset", "Not available")

        except (KeyError, TypeError, ValueError) as error:
            raise ValueError(
                "The Sunrise-Sunset API returned invalid data."
            ) from error

        return cls(
            date=date,
            sunrise=sunrise,
            sunset=sunset,
            day_length=day_length,
            moon_phase=moon_phase,
            moon_illumination=moon_illumination,
            moonrise=moonrise,
            moonset=moonset
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "date": self.date,
            "sunrise": self.sunrise,
            "sunset": self.sunset,
            "day_length": self.day_length,
            "moon_phase": self.moon_phase,
            "moon_illumination": self.moon_illumination,
            "moonrise": self.moonrise,
            "moonset": self.moonset
        }

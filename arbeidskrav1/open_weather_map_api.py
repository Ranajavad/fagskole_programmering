
from datetime import datetime, timedelta

import keyring

from openweathermap_api import OpenWeatherMapApi
from sunrise_sunset_api import SunriseSunsetApi


# API URLs
GEO_URL = "https://api.openweathermap.org/geo/1.0/direct"
SUN_URL = "https://api.sunrise-sunset.org/v2"


def get_api_key() -> str:

    api_key = keyring.get_password(
        "openweathermap",
        "api-key"
    )

    if not api_key:
        raise ValueError(
            "OpenWeatherMap API key not found. "
            "Please save your API key in Keyring."
        )

    return api_key


def get_city() -> str:

    while True:
        city = input(
            "\nEnter a Norwegian city (default: Oslo): "
        ).strip()

        if not city:
            city = "Oslo"

        if not city.replace(" ", "").isalpha():
            print(
                "Please enter a valid city name using letters only."
            )
            continue

        return city


def get_coordinates(city: str, api_key: str):

    params = {
        "q": f"{city},NO",
        "limit": 1,
        "appid": api_key
    }

    api = OpenWeatherMapApi(GEO_URL, params)

    return api.getresults()


def get_sun_data(
    lat: float,
    lon: float,
    date_start: str,
    date_end: str
):

    params = {
        "lat": lat,
        "lng": lon,
        "date_start": date_start,
        "date_end": date_end
    }

    api = SunriseSunsetApi(SUN_URL, params)

    return api.getresults()


def show_today_information(
    lat: float,
    lon: float,
    today: str
) -> None:
    print("\n--- Today's sun and moon information ---")

    today_data = get_sun_data(
        lat,
        lon,
        today,
        today
    )

    if not today_data:
        print("No information available for today.")
        return

    today_result = today_data[0]

    print(f"Date: {today_result.date}")
    print(f"Sunrise: {today_result.sunrise}")
    print(f"Sunset: {today_result.sunset}")

    print(
        "Day length: "
        f"{timedelta(seconds=today_result.day_length)}"
    )

    print(f"Moon phase: {today_result.moon_phase}")
    print(
        f"Moon illumination: "
        f"{today_result.moon_illumination}%"
    )
    print(f"Moonrise: {today_result.moonrise}")
    print(f"Moonset: {today_result.moonset}")


def show_september_analysis(
    lat: float,
    lon: float
) -> None:

    print("\n--- September 2026 daylight analysis ---")

    september_days = get_sun_data(
        lat,
        lon,
        "2026-09-01",
        "2026-09-30"
    )

    if len(september_days) < 2:
        print(
            "Not enough data available for the September analysis."
        )
        return

    first_day = september_days[0]
    last_day = september_days[-1]

    difference_seconds = (
        first_day.day_length - last_day.day_length
    )

    difference = timedelta(seconds=difference_seconds)

    print(
        f"September 1 day length: "
        f"{timedelta(seconds=first_day.day_length)}"
    )

    print(
        f"September 30 day length: "
        f"{timedelta(seconds=last_day.day_length)}"
    )

    print(f"Days became shorter by: {difference}")

    print(
        f"The daylight decreased by {difference} "
        "during September 2026."
    )


def show_moon_analysis(
    lat: float,
    lon: float
) -> None:

    print("\n--- Moon analysis: last six months ---")

    today_datetime = datetime.now()
    six_months_ago = today_datetime - timedelta(days=183)

    start_date = six_months_ago.strftime("%Y-%m-%d")
    end_date = today_datetime.strftime("%Y-%m-%d")

    six_months_days = get_sun_data(
        lat,
        lon,
        start_date,
        end_date
    )

    if not six_months_days:
        print("No moon information available for this period.")
        return

    brightest_day = max(
        six_months_days,
        key=lambda day: day.moon_illumination
    )

    print(f"Period: {start_date} to {end_date}")
    print(f"Brightest moon date: {brightest_day.date}")
    print(f"Moon phase: {brightest_day.moon_phase}")

    print(
        f"Moon illumination: "
        f"{brightest_day.moon_illumination}%"
    )


def show_datetime_example() -> None:

    print("\n--- Datetime example ---")

    dt = datetime.fromisoformat(
        "2026-09-15T07:59:52+02:00"
    )

    print(f"Datetime: {dt}")
    print(f"Date: {dt.date()}")
    print(f"Time: {dt.time()}")

    dt2 = datetime.fromisoformat(
        "2026-09-16T07:59:52+02:00"
    )

    duration = dt2 - dt

    print(f"Duration: {duration}")

    formatted = dt.strftime("%Y-%m-%d %H:%M:%S")

    print(f"Formatted date: {formatted}")


def main() -> None:
    try:
        api_key = get_api_key()

        city = get_city()

        print(f"\nFinding coordinates for {city}...")

        geo_data = get_coordinates(city, api_key)

        print(geo_data)

        lat = geo_data.lat
        lon = geo_data.lon

        today = datetime.now().strftime("%Y-%m-%d")

        show_today_information(lat, lon, today)

        show_september_analysis(lat, lon)

        show_moon_analysis(lat, lon)

        show_datetime_example()

    except (ValueError, LookupError, RuntimeError) as error:
        print(f"\nError: {error}")

    except KeyboardInterrupt:
        print("\nProgram stopped by user.")


if __name__ == "__main__":
    main()

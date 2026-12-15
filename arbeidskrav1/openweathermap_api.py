
from typing import Any

from api_base import ApiBase
from data_models import GeoData


class OpenWeatherMapApi(ApiBase):

    def __init__(self, url: str, params: dict[str, Any]):
        super().__init__(url, params)

    def getresults(self) -> GeoData:

        parser = self.getrequest()

        if not isinstance(parser, list):
            raise ValueError(
                "OpenWeatherMap returned an unexpected response."
            )

        if not parser:
            raise LookupError(
                "No location was found. Check the city name."
            )

        if not isinstance(parser[0], dict):
            raise ValueError(
                "OpenWeatherMap returned invalid location data."
            )

        return GeoData.from_api(parser[0])


from typing import Any

from api_base import ApiBase
from data_models import SunData


class SunriseSunsetApi(ApiBase):

    def __init__(self, url: str, params: dict[str, Any]):
        super().__init__(url, params)

    def getresults(self) -> list[SunData]:

        parser = self.getrequest()

        if not isinstance(parser, dict):
            raise ValueError(
                "Sunrise-Sunset API returned an unexpected response."
            )

        data = parser.get("days")

        if not isinstance(data, list):
            raise ValueError(
                "The API response does not contain valid day data."
            )

        if not data:
            raise LookupError(
                "No sunrise or sunset data was returned."
            )

        results: list[SunData] = []

        for record in data:
            if not isinstance(record, dict):
                raise ValueError(
                    "The API returned an invalid daily record."
                )

            results.append(SunData.from_api(record))

        return results

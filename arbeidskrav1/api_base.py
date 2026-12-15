
from abc import ABC, abstractmethod
from typing import Any

import requests


class ApiBase(ABC):

    def __init__(self, url: str, params: dict[str, Any]):
        self.url = url
        self.params = params

    def getrequest(self) -> Any:

        try:
            response = requests.get(
                self.url,
                params=self.params,
                timeout=10
            )

            response.raise_for_status()

            try:
                return response.json()

            except ValueError as error:
                raise ValueError(
                    "The API returned an invalid JSON response."
                ) from error

        except requests.exceptions.Timeout as error:
            raise RuntimeError(
                "The API request timed out. Please try again."
            ) from error

        except requests.exceptions.ConnectionError as error:
            raise RuntimeError(
                "Could not connect to the API. "
                "Check your internet connection."
            ) from error

        except requests.exceptions.HTTPError as error:
            status_code = response.status_code

            if status_code == 401:
                message = "Invalid or missing API key."
            elif status_code == 404:
                message = "The requested resource was not found."
            elif status_code == 429:
                message = "API rate limit exceeded. Try again later."
            else:
                message = f"API request failed with status {status_code}."

            raise RuntimeError(message) from error

        except requests.exceptions.RequestException as error:
            raise RuntimeError(
                "An unexpected error occurred during the API request."
            ) from error

    @abstractmethod
    def getresults(self) -> Any:
        pass

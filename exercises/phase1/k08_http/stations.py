import httpx

STATIONS_PATH = "/api/v1/hydrometrie/referentiel/stations"
MAX_ATTEMPTS = 3


class ApiError(Exception):
    """The API refused the request or kept failing."""


def fetch_stations(client: httpx.Client, department: str) -> list[dict]:
    """All stations of a department as [{"code": ..., "name": ...}]. See README.md."""
    raise NotImplementedError

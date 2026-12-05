import httpx
import pytest

from stations import ApiError, fetch_stations

BASE = "https://hubeau.eaufrance.fr"
PATH = "/api/v1/hydrometrie/referentiel/stations"
PAGE2 = f"{BASE}{PATH}?code_departement=33&size=100&page=2"


def station(code, name):
    return {"code_station": code, "libelle_station": name, "code_departement": "33"}


def make_client(handler):
    return httpx.Client(base_url=BASE, transport=httpx.MockTransport(handler))


def test_single_page_and_query_parameters():
    seen = []

    def handler(request):
        seen.append(request)
        return httpx.Response(200, json={"count": 1, "next": None, "data": [station("A1", "La Garonne à Bordeaux")]})

    assert fetch_stations(make_client(handler), "33") == [{"code": "A1", "name": "La Garonne à Bordeaux"}]
    assert seen[0].url.path == PATH
    assert seen[0].url.params["code_departement"] == "33"
    assert seen[0].url.params["size"] == "100"


def test_follows_next_until_null():
    def handler(request):
        if request.url.params.get("page") == "2":
            return httpx.Response(200, json={"count": 3, "next": None, "data": [station("C3", "Le Lot")]})
        return httpx.Response(
            200, json={"count": 3, "next": PAGE2, "data": [station("A1", "La Garonne"), station("B2", "La Dordogne")]}
        )

    codes = [s["code"] for s in fetch_stations(make_client(handler), "33")]
    assert codes == ["A1", "B2", "C3"]


def test_retries_server_error_then_succeeds():
    calls = []

    def handler(request):
        calls.append(1)
        if len(calls) == 1:
            return httpx.Response(503)
        return httpx.Response(200, json={"count": 1, "next": None, "data": [station("A1", "La Garonne")]})

    assert len(fetch_stations(make_client(handler), "33")) == 1
    assert len(calls) == 2


def test_gives_up_after_three_server_errors():
    calls = []

    def handler(request):
        calls.append(1)
        return httpx.Response(503)

    with pytest.raises(ApiError):
        fetch_stations(make_client(handler), "33")
    assert len(calls) == 3


def test_client_error_is_not_retried():
    calls = []

    def handler(request):
        calls.append(1)
        return httpx.Response(404)

    with pytest.raises(ApiError):
        fetch_stations(make_client(handler), "99")
    assert len(calls) == 1

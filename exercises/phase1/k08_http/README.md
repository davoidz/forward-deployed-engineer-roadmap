# k08 · HTTP (90 min)

Most FDE work starts with "can we get the data out of their system?". Usually that means calling an API page by page and surviving its bad moments.

## The task

The API is modelled on Hub'Eau, the French public water-data API that Project 3 uses. Here it is simulated, so no network is needed.

Write `fetch_stations(client, department)` in `stations.py`:

- Call `GET /api/v1/hydrometrie/referentiel/stations` with query parameters `code_departement=<department>` and `size=100`, using the `httpx.Client` you are given (its `base_url` is already set).
- Each response looks like:

  ```json
  {"count": 3, "next": "https://.../stations?code_departement=33&size=100&page=2",
   "data": [{"code_station": "O972001001", "libelle_station": "La Garonne à Bordeaux", "...": "..."}]}
  ```

- While `next` is not `null`, request that URL (it is absolute) and keep collecting.
- Return `[{"code": ..., "name": ...}, ...]` in the order the API gave them.
- A 5xx response is temporary: try again, up to **3 attempts in total** for that request. If all 3 fail, raise `ApiError`.
- A 4xx response is your mistake: raise `ApiError` immediately, no retry.

No need to wait between retries in this kata. In real code you would add a short, growing pause (backoff).

## Concepts

`httpx`, query parameters, `while` loops, `response.status_code`, `response.json()`, custom exceptions, retry loops.

## Docs

- https://www.python-httpx.org/quickstart/
- https://www.python-httpx.org/advanced/clients/
- https://hubeau.eaufrance.fr/page/api-hydrometrie (the real API, for curiosity)

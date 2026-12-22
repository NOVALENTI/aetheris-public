# Aetheris

An API that reads approved web pages and returns only what they say. It checks who is asking and where they want to go before it fetches anything, and every line it returns exists in the source.

[![Aetheris stopping a lookalike address at the third check](https://raw.githubusercontent.com/NOVALENTI/NOVALENTI/main/workbench/img/aetheris.png)](https://novalenti-workbench.onrender.com/#aetheris)

**[Send it a request in your browser](https://novalenti-workbench.onrender.com/#aetheris)**, including some it should refuse. That page runs the same rules in JavaScript against bundled sample pages. This repository is the Python service.

## Why it exists

A service that fetches any URL it is given can be aimed at internal systems. That attack is called server-side request forgery. Aetheris refuses everything that isn’t on a list of exact host names.

```mermaid
flowchart LR
  A[Request] --> B{Token valid?} -->|yes| C{HTTPS and on the list?} -->|yes| D[Read, up to 200 KB] --> E[Keep source lines] --> F[JSON]
  B -->|no| X[401]
  C -->|no| Y[422]
  D -->|fails| Z[502, no details]
```

## Run it

Python 3.11 or later.

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e '.[test]'
export APP_ACCESS_TOKEN='choose-a-long-secret'
export ALLOWED_SOURCE_HOSTS='example.com'
uvicorn aetheris.api:app --reload
```

```bash
curl -X POST http://127.0.0.1:8000/extract \
  -H 'Content-Type: application/json' \
  -H 'X-Proxy-Key: choose-a-long-secret' \
  -d '{"url":"https://example.com/","topic":"documentation"}'
```

| Endpoint | What it does |
| --- | --- |
| `GET /healthz` | Confirms the service is running, and nothing else |
| `POST /extract` | Returns a headline and up to five lines from the page |

## Decisions worth knowing

- **It refuses by default.** With no token set, or an empty list, every request fails.
- **Host names must match exactly.** `example.com.evil.test` is refused, and so are IP addresses, custom ports and embedded passwords.
- **Tokens are compared in constant time**, so response time doesn’t give hints.
- **Nothing is generated.** Lines are cleaned of extra spaces and repeats, and returned as written.
- **Provider errors stay private.** Callers see “Content provider unavailable”.

## Limits

There is no rate limiting or audit log, and the service is not deployed publicly. Pages are read through Jina Reader, a third party, so don’t send private addresses. Review security and add operational limits before hosting it.

## Tests

```bash
pytest -q
```

The tests run offline with a stand-in provider.

## Rights

© 2026 Valentino Herrera. All rights reserved. You may view and fork this repository under GitHub’s terms. For commercial use or adapted versions, email [valentinoherreraofficial@gmail.com](mailto:valentinoherreraofficial@gmail.com).

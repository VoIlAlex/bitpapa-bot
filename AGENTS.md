# Bitpapa bot

Keeps the price of sell offers on Bitpapa just below the competition, talks to the buyers in the trade chat and sends
them QIWI bills. A small web panel configures the offers.

## Layout

- `app/`: Python 3.14, run from this folder (imports start at `app/`, for example `from db.models import Offer`).
  - `main.py`, `api/v1/`: FastAPI, everything under `/api/v1/`. Login with JWT; live prices over a websocket.
  - `celery_app.py`: checks an offer with Bitpapa after it was created or changed.
  - `tasks/`: endless workers, started with `xcli.py start <name>`. `tasks/base.py` has the loop.
  - `service/trade_bot/`: what happens in a trade. `service/external/`: the Bitpapa and QIWI clients.
  - `db/models/`: SQLAlchemy tables, which also hold the queries. `alembic/`: migrations.
  - `config.py`: the only place that reads environment variables.
- `config_front/`: the panel, React 19 with Vite, jotai and SCSS. Its `nginx.conf` also passes `/api/v1/` to the API.
- `provision/`: the Dockerfiles. `docker-compose.yml`: the whole project. `docker-compose.dev.yml`: only the databases.

## Commands

`task --list` shows all of them. The ones for daily work:

```
task env && task install       # once: .env with random keys, dependencies
task dev                       # API on :8003 and panel on :3000, with reload
task user:create:dev -- <username> <password>
task test                      # pytest, needs Docker for the database
task lint                      # ruff and ESLint, both must pass
task migrate:new -- "text"     # after a change in db/models
task up                        # everything in Docker, panel on http://localhost:8555
```

Dependencies: `uv add <package>` in `app/`, `corepack pnpm add <package>` in `config_front/`. Commit the lock files.

## Settings

`.env.example` lists all of them. Required: `POSTGRES_PASSWORD`, `JWT_SECRET_KEY`, `JWT_REFRESH_SECRET_KEY`, and
`BITPAPA_TOKEN` for the workers. A new setting goes into `config.py`, `.env.example` and `docker-compose.yml`.

## Keep in mind

- Workers act on a real account: with a valid `BITPAPA_TOKEN`, `task up` and `task dev:worker` change prices, write to
  buyers and complete trades. Use a made-up token when you only work on the panel or the API. There is no sandbox.
- Call async code from synchronous code with `service.aio.run()`, never with `asyncio.run()`: the connection pool belongs
  to one event loop.
- Fields of `service/external/*/schema.py` describe answers of other systems. An optional one needs `= None`.
- Texts for buyers can be replaced with files in `app/templates/` (see README). They are copied into the image.
- The Vite variable `VITE_API_URL` comes from `API_URL` at build time. Leave it relative, so that one image fits all hosts.
- ruff does not format this code. Keep the style of the file that you change.

## Deployment

One `docker compose` project. `migrate` runs first and ends; only `config_front` has a port (8080 in the container). The
workers poll Bitpapa all the time, so the project must not be put to sleep when nobody visits the panel. Data lives in the
volumes `data-postgres` and `redis-data`.

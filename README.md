# KPI Automation MCP Server

A Model Context Protocol (MCP) Server exposing Exploratory Data Analysis (EDA) tools for automated AgTech KPI insight automation using DGSIAP open data.

## Quick Start 🚀

1. Set up PostgresSQL database with MCP Server.

```Shell
docker compose up -d
```

```bash
proyecto/
├── app/
│   ├── __init__.py
│   ├── main.py          # App FastAPI, lifespan (httpx.AsyncClient) y exception handler global
│   ├── db.py            # Engine (postgresql+psycopg://), SessionLocal, get_db y get_http_client
│   ├── models.py        # Base, User, Order y constraints nombrados (uq_*, ck_*, fk_*)
│   ├── schemas.py       # Esquemas Pydantic de entrada (Request) y salida (Response)
│   ├── errors.py        # ErrorDeDominio, extraer_datos_pg, mapear_error_integridad y mapa HTTP
│   ├── services.py      # Lógica de negocio (BD con commit/rollback + llamadas externas con httpx)
│   └── routes.py        # Endpoints de FastAPI que conectan schemas, dependencias y services
└── tests/
    ├── __init__.py
    ├── conftest.py      # Fixtures de BD con savepoints/rollback, TestClient, ASGITransport y MockTransport
    ├── test_errors.py   # Pruebas unitarias de extracción y mapeo de errores de integridad
    ├── test_services.py # Pruebas de servicios (BD real con rollback y clientes externos con MockTransport)
    └── test_routes.py   # Pruebas de endpoints vía TestClient / ASGITransport + exception handler global
```

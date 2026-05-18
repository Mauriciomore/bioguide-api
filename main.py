from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
import os

load_dotenv()

from database import Base, engine
# Importar los modelos con alias para que el nombre 'app' no quede en el namespace
# y no colisione con la instancia FastAPI que se llama 'app' mas abajo
import app.models as _models  # noqa: F401 — registro de modelos para SQLAlchemy
from app.routers import products, categories, search

# Crear las tablas en la DB al iniciar (SQLite en dev, MySQL en prod)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="BioGuide API",
    description="Motor inteligente de bienestar y productos naturales",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

_raw = os.getenv("CORS_ORIGINS", "").strip()
# Con allow_origins=["*"] NO se puede usar allow_credentials=True (viola la spec CORS).
# Si se definen orígenes explícitos se habilitan credentials; si no, se abre a todos sin credentials.
if _raw and _raw != "*":
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[o.strip() for o in _raw.split(",")],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
else:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=False,
        allow_methods=["*"],
        allow_headers=["*"],
    )

app.include_router(products.router)
app.include_router(categories.router)
app.include_router(search.router)

# Garantiza que los headers CORS lleguen incluso en respuestas 500 no controladas
@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"detail": f"Error interno: {type(exc).__name__}: {exc}"},
        headers={"Access-Control-Allow-Origin": "*"},
    )

@app.get("/", tags=["Health"])
def root():
    """Health check — confirma que la API esta corriendo."""
    return {
        "name":    "BioGuide API",
        "version": "1.0.0",
        "status":  "ok",
        "docs":    "/docs"
    }

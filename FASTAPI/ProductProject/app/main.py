from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from app.api.routes.product_routes import router as product_router
from app.repositories.product_repository import ProductRepository
from app.services.product_service import ProductService


app = FastAPI(
    title="Product API",
    description="Product Management REST API",
    version="1.0"
)


# -----------------------------
# CORS
# -----------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# -----------------------------
# Repository
# -----------------------------

repository = ProductRepository()


# -----------------------------
# Service
# -----------------------------

app.state.product_service = ProductService(repository)


# -----------------------------
# API Routes
# -----------------------------

app.include_router(product_router)


# -----------------------------
# Frontend Path
# -----------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

FRONTEND_DIR = BASE_DIR / "frontend"


# -----------------------------
# CSS
# -----------------------------

app.mount(
    "/css",
    StaticFiles(directory=FRONTEND_DIR / "css"),
    name="css"
)


# -----------------------------
# JavaScript
# -----------------------------

app.mount(
    "/js",
    StaticFiles(directory=FRONTEND_DIR / "js"),
    name="js"
)


# -----------------------------
# Frontend Pages
# -----------------------------

@app.get("/", include_in_schema=False)
def home():
    return FileResponse(FRONTEND_DIR / "index.html")


@app.get("/add-product.html", include_in_schema=False)
def add_product():
    return FileResponse(FRONTEND_DIR / "add-product.html")


@app.get("/edit-product.html", include_in_schema=False)
def edit_product():
    return FileResponse(FRONTEND_DIR / "edit-product.html")
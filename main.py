
from pathlib import Path
import json

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .database import get_connection
from .recommender import recommend_products
from .ai_engine import analyze_shopping_request


# ==========================================
# 1. Project paths
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"


# ==========================================
# 2. Create FastAPI application
# ==========================================

app = FastAPI(
    title="SmartShop AI API",
    description="Smart Shopping Assistant",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================
# 3. Category names
# ==========================================

CATEGORY_NAMES = {
    "electronics": "الکترونیک",
    "home": "خانه و آشپزخانه",
    "fashion": "مد و پوشاک",
    "sports": "ورزش",
    "books": "کتاب",
    "beauty": "زیبایی و سلامت"
}


# ==========================================
# 4. Product formatter
# ==========================================

def format_product(row):
    product = dict(row)

    if product.get("features"):
        product["features"] = json.loads(product["features"])
    else:
        product["features"] = {}

    product["category_name"] = CATEGORY_NAMES.get(
        product["category"],
        product["category"]
    )

    return product


# ==========================================
# 5. Homepage
# ==========================================

@app.get("/")
def home():
    return FileResponse(FRONTEND_DIR / "index.html")


# ==========================================
# 6. Health check
# ==========================================

@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "project": "SmartShop AI"
    }


# ==========================================
# 7. Categories API
# ==========================================

@app.get("/api/categories")
def get_categories():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT category, COUNT(*) AS product_count
        FROM products
        GROUP BY category
        ORDER BY category
    """)

    categories = [
        {
            "id": row["category"],
            "name": CATEGORY_NAMES.get(
                row["category"],
                row["category"]
            ),
            "product_count": row["product_count"]
        }
        for row in cursor.fetchall()
    ]

    connection.close()
    return categories


# ==========================================
# 8. Products API
# ==========================================

@app.get("/api/products")
def get_products(
    category: str | None = None,
    search: str | None = None,
    min_price: int | None = Query(default=None, ge=0),
    max_price: int | None = Query(default=None, ge=0)
):
    connection = get_connection()
    cursor = connection.cursor()

    query = "SELECT * FROM products WHERE stock = 1"
    params = []

    if category:
        query += " AND category = ?"
        params.append(category)

    if search:
        query += " AND (name LIKE ? OR brand LIKE ? OR description LIKE ?)"
        search_term = f"%{search}%"
        params.extend([
            search_term,
            search_term,
            search_term
        ])

    if min_price is not None:
        query += " AND price >= ?"
        params.append(min_price)

    if max_price is not None:
        query += " AND price <= ?"
        params.append(max_price)

    query += " ORDER BY rating DESC"

    cursor.execute(query, params)

    products = [
        format_product(row)
        for row in cursor.fetchall()
    ]

    connection.close()

    return {
        "count": len(products),
        "products": products
    }


# ==========================================
# 9. Single product API
# ==========================================

@app.get("/api/products/{product_id}")
def get_product(product_id: int):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM products WHERE id = ?",
        (product_id,)
    )

    row = cursor.fetchone()
    connection.close()

    if row is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return format_product(row)


# ==========================================
# 10. Recommendation API
# ==========================================

class RecommendationRequest(BaseModel):
    category: str | None = None
    budget: int | None = Field(default=None, ge=0)
    keywords: list[str] = Field(default_factory=list)
    preferred_brand: str | None = None
    min_rating: float | None = Field(
        default=None,
        ge=0,
        le=5
    )
    limit: int = Field(default=5, ge=1, le=20)


@app.post("/api/recommend")
def get_recommendations(request: RecommendationRequest):

    recommendations = recommend_products(
        category=request.category,
        budget=request.budget,
        keywords=request.keywords,
        preferred_brand=request.preferred_brand,
        min_rating=request.min_rating,
        limit=request.limit
    )

    return {
        "count": len(recommendations),
        "recommendations": recommendations
    }


# ==========================================
# 11. AI Chat API
# ==========================================

class ChatRequest(BaseModel):
    message: str = Field(
        min_length=2,
        max_length=2000
    )


@app.post("/api/chat")
def chat_with_smartshop(request: ChatRequest):

    try:
        preferences = analyze_shopping_request(
            request.message
        )

        recommendations = recommend_products(
            category=preferences.get("category"),
            budget=preferences.get("budget"),
            keywords=preferences.get("keywords") or [],
            preferred_brand=preferences.get("preferred_brand"),
            limit=5
        )

        if recommendations:
            answer = (
                "این محصولات را بر اساس درخواستت پیشنهاد می‌کنم."
            )
        else:
            answer = (
                "متأسفانه محصولی مطابق شرایطت پیدا نکردم. "
                "می‌توانی بودجه یا معیارهایت را تغییر بدهی."
            )

        return {
            "message": request.message,
            "preferences": preferences,
            "answer": answer,
            "recommendations": recommendations
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Chat processing failed: {str(error)}"
        )


# ==========================================
# 12. Serve frontend CSS and JavaScript
# ==========================================

app.mount(
    "/static",
    StaticFiles(directory=str(FRONTEND_DIR)),
    name="static"
)

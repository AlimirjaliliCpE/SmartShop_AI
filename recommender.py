
from .database import get_all_products


def recommend_products(
    category=None,
    budget=None,
    keywords=None,
    preferred_brand=None,
    min_rating=None,
    limit=5
):
    products = get_all_products()

    keywords = keywords or []
    keywords = [
        str(word).strip().lower()
        for word in keywords
        if str(word).strip()
    ]

    preferred_brand = (
        preferred_brand.strip().lower()
        if preferred_brand else None
    )

    # فیلتر اولیه محصولات
    candidates = []

    for product in products:
        if not product["stock"]:
            continue

        if category and product["category"] != category:
            continue

        if budget is not None and product["price"] > budget:
            continue

        if min_rating is not None and product["rating"] < min_rating:
            continue

        candidates.append(product)

    results = []

    for product in candidates:
        score = 0
        reasons = []
        applicable_weights = 0
        earned_weights = 0

        # ۱. تطبیق دسته‌بندی
        if category:
            applicable_weights += 35
            earned_weights += 35
            reasons.append("در دسته‌بندی موردنظر شما قرار دارد")

        # ۲. تناسب قیمت با بودجه
        if budget is not None:
            applicable_weights += 30
            earned_weights += 30
            reasons.append("قیمت محصول در محدوده بودجه شماست")

        # ۳. تطبیق کلمات کلیدی با اطلاعات محصول
        if keywords:
            applicable_weights += 20

            searchable_text = " ".join([
                str(product.get("name", "")),
                str(product.get("brand", "")),
                str(product.get("description", "")),
                str(product.get("features", ""))
            ]).lower()

            matched_keywords = [
                word for word in keywords
                if word in searchable_text
            ]

            keyword_score = (
                len(matched_keywords) / len(keywords)
            ) * 20

            earned_weights += keyword_score

            if matched_keywords:
                reasons.append(
                    "با نیازهای شما مطابقت دارد: "
                    + "، ".join(matched_keywords)
                )

        # ۴. برند ترجیحی
        if preferred_brand:
            applicable_weights += 10

            if preferred_brand in product["brand"].lower():
                earned_weights += 10
                reasons.append("از برند موردعلاقه شماست")

        # ۵. امتیاز کاربران
        applicable_weights += 5

        rating = float(product.get("rating") or 0)
        rating_score = min(rating / 5, 1) * 5

        earned_weights += rating_score

        if rating >= 4:
            reasons.append("امتیاز کاربران بالایی دارد")

        # محاسبه امتیاز نهایی از ۱۰۰
        final_score = (
            earned_weights / applicable_weights * 100
            if applicable_weights else 0
        )

        results.append({
            "product": product,
            "score": round(final_score, 2),
            "reasons": reasons
        })

    # مرتب‌سازی از بهترین پیشنهاد به پایین‌ترین
    results.sort(
        key=lambda item: (
            item["score"],
            item["product"]["rating"]
        ),
        reverse=True
    )

    return results[:limit]

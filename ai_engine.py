
import ollama
import json

MODEL_NAME = "gpt-oss:20b"


SYSTEM_PROMPT = """
You are the AI assistant of SmartShop AI.

Your task is to understand Persian or English shopping requests
and extract structured shopping preferences.

Available categories:
- electronics
- home
- fashion
- sports
- books
- beauty

Return ONLY valid JSON with this structure:

{
    "category": null,
    "budget": null,
    "keywords": [],
    "preferred_brand": null
}

Rules:
1. Budget must be an integer in Iranian Toman.
2. Convert million Toman correctly.
3. Extract relevant product keywords.
4. Use only the available category names.
5. If a field is unknown, return null.
6. Do not invent user preferences.
"""


def analyze_shopping_request(user_message):

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": user_message
            }
        ],
        format="json"
    )

    content = response["message"]["content"]

    try:
        result = json.loads(content)
    except json.JSONDecodeError:
        raise ValueError("AI returned invalid JSON")

    return result


if __name__ == "__main__":

    test_message = (
        "یه هدفون سونی برای موسیقی می‌خوام "
        "تا سقف ۵ میلیون تومان"
    )

    result = analyze_shopping_request(test_message)

    print(json.dumps(
        result,
        ensure_ascii=False,
        indent=4
    ))

from typing import Literal


FitType = Literal["slim", "regular", "relaxed"]


def recommend_size(
    height_cm: float,
    weight_kg: float,
    fit: FitType = "regular",
    category: str = "top",
) -> dict:
    """Recommend a basic clothing size from height, weight, and preferred fit."""
    if height_cm <= 0 or weight_kg <= 0:
        raise ValueError("Height and weight must be positive.")
    if fit not in ("slim", "regular", "relaxed"):
        raise ValueError("Fit must be slim, regular, or relaxed.")

    bmi = weight_kg / ((height_cm / 100) ** 2)
    score = bmi + (height_cm - 170) * 0.08

    if fit == "slim":
        score -= 1.2
    elif fit == "relaxed":
        score += 1.5

    if score < 19.5:
        size = "XS"
    elif score < 21.5:
        size = "S"
    elif score < 24.5:
        size = "M"
    elif score < 27.5:
        size = "L"
    elif score < 30.5:
        size = "XL"
    else:
        size = "XXL"

    return {
        "category": category,
        "fit": fit,
        "recommended_size": size,
        "confidence": "basic_heuristic",
    }

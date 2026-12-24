from flask import Flask, jsonify, request

from size_engine import recommend_size


app = Flask(__name__)


@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return response


@app.get("/api/health")
def health():
    return jsonify({"status": "ok"})


@app.post("/api/recommend-size")
def recommend():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Request body must be a JSON object."}), 400

    try:
        height_cm = float(data["height_cm"])
        weight_kg = float(data["weight_kg"])
        fit = data.get("fit", "regular")
        category = data.get("category", "top")

        if not isinstance(category, str) or not category.strip():
            raise ValueError("Category must be a non-empty string.")

        result = recommend_size(height_cm, weight_kg, fit, category.strip())
        return jsonify(result)
    except KeyError as exc:
        return jsonify({"error": f"Missing required field: {exc.args[0]}"}), 400
    except (TypeError, ValueError) as exc:
        return jsonify({"error": str(exc)}), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

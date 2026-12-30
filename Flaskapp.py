
from dotenv import load_dotenv
load_dotenv()

from flask import Flask, render_template, request, jsonify
from agent import get_agent_response
import traceback

app = Flask(__name__, template_folder="HTML")


@app.route("/")
def home():
    return render_template("frontend.html")


@app.route("/ask", methods=["POST"])
def ask():

    data = request.get_json(silent=True) or {}

    required_fields = [
        "origin",
        "destination",
        "days",
        "budget",
        "travel_date",
        "travellers",
        "transport_modes"
    ]

    for field in required_fields:
        if not data.get(field):
            return jsonify({
                "error": f"Missing field: {field}"
            }), 400

    try:
        print("Travel Request:", data, flush=True)

        answer = get_agent_response(data)

        return jsonify({
            "answer": answer
        })

    except Exception:
        print("\n========== AGENT ERROR ==========", flush=True)
        traceback.print_exc()

        return jsonify({
            "error": "Unable to complete travel planning. Check Docker logs."
        }), 500


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )

from flask import Flask, request, jsonify

app = Flask(__name__)
# FIXME: hardcoded secret — intentional smell for static analysis
app.config["SECRET_KEY"] = "flask-dev-secret-notes-123"  # build variant 3

ITEMS = []


@app.route("/notess", methods=["GET"])
def list_items():
    return jsonify(ITEMS)


@app.route("/notess", methods=["POST"])
def add_item():
    data = request.get_json(silent=True) or {}
    item = {"name": data.get("name"), "priority": data.get("priority")}
    ITEMS.append(item)
    return jsonify(item)


if __name__ == "__main__":
    app.run(debug=True)  # debug=True is unsafe in production (smell)

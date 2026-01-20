from flask import Flask, render_template, request, redirect, url_for
import json
import os
import random

app = Flask(__name__)

DATA_FILE = "data.json"

def load_cards():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_cards(cards):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(cards, f, indent=4, ensure_ascii=False)

def random_color():
    return "#{:06x}".format(random.randint(0, 0xFFFFFF))

@app.route("/")
def index():
    cards = load_cards()
    return render_template("index.html", cards=cards)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        cards = load_cards()

        new_id = max([c["id"] for c in cards], default=0) + 1

        new_card = {
            "id": new_id,
            "title": request.form["title"],
            "description": request.form["description"],
            "link": request.form["link"],
            "color": random_color()
        }

        cards.append(new_card)
        save_cards(cards)

        return redirect(url_for("index"))

    return render_template("add.html")

@app.route("/edit/<int:card_id>", methods=["GET", "POST"])
def edit(card_id):
    cards = load_cards()
    card = next((c for c in cards if c["id"] == card_id), None)

    if not card:
        return "Tarjeta no encontrada", 404

    if request.method == "POST":
        card["title"] = request.form["title"]
        card["description"] = request.form["description"]
        card["link"] = request.form["link"]

        save_cards(cards)
        return redirect(url_for("index"))

    return render_template("edit.html", card=card)


if __name__ == "__main__":
    app.run(debug=False,host="0.0.0.0",port=5000)

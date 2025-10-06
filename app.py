from flask import Flask, jsonify, request, abort

app = Flask(__name__)

# Жадыдағы кітаптар тізімі
books = []
next_id = 1


# --- Барлық кітаптарды алу ---
@app.route("/books", methods=["GET"])
def get_books():
    return jsonify(books)


# --- Кітапты ID бойынша алу ---
@app.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):
    for book in books:
        if book["id"] == book_id:
            return jsonify(book)
    abort(404, description="Кітап табылмады")


# --- Жаңа кітап қосу ---
@app.route("/books", methods=["POST"])
def add_book():
    global next_id
    data = request.get_json()

    # Мәліметті тексеру
    if not data or "title" not in data or "author" not in data or "year" not in data:
        abort(400, description="Барлық өрістерді енгізіңіз: title, author, year")

    new_book = {
        "id": next_id,
        "title": data["title"],
        "author": data["author"],
        "year": data["year"]
    }
    books.append(new_book)
    next_id += 1

    return jsonify(new_book), 201


# --- Кітапты жаңарту ---
@app.route("/books/<int:book_id>", methods=["PUT"])
def update_book(book_id):
    data = request.get_json()
    for book in books:
        if book["id"] == book_id:
            book["title"] = data.get("title", book["title"])
            book["author"] = data.get("author", book["author"])
            book["year"] = data.get("year", book["year"])
            return jsonify(book)
    abort(404, description="Кітап табылмады")


# --- Кітапты жою ---
@app.route("/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            return jsonify({"message": "Кітап жойылды"})
    abort(404, description="Кітап табылмады")


# --- Қате хабарламалар ---
@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": error.description}), 404

@app.errorhandler(400)
def bad_request(error):
    return jsonify({"error": error.description}), 400


if __name__ == "__main__":
    app.run(debug=True)

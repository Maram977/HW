from flask import Flask, render_template, jsonify

app = Flask(__name__)

products = [
    {"id": 1, "name": "Laptop", "price": 1200},
    {"id": 2, "name": "Phone", "price": 800},
    {"id": 3, "name": "Tablet", "price": 600},
    {"id": 4, "name": "Smartwatch", "price": 250},
    {"id": 5, "name": "Headphones", "price": 150}
]


@app.route("/")
def index():
    return render_template("index.html", products=products)


@app.route("/api/products")
@app.route("/api/products/<search>")
def get_products(search=None):
    if search is None:
        return jsonify(products)

    filtered_results = []
    for item in products:
        if search.lower() in item["name"].lower():
            filtered_results.append(item)

    return jsonify(filtered_results)


if __name__ == "__main__":
    app.run(debug=True)
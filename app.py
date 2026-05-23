from flask import Flask, jsonify, send_from_directory

app = Flask(__name__)

products = [
    {"id": 1, "name": "Laptop", "price": 50000},
    {"id": 2, "name": "Phone", "price": 20000},
    {"id": 3, "name": "Headphones", "price": 3000}
]


@app.route("/")
def home():
    return "Welcome to Product API"


@app.route("/products")
def get_products():
    return jsonify(products)


# Favicon Route
@app.route('/favicon.ico')
def favicon():
    return send_from_directory(
        'static',
        'favicon.ico',
        mimetype='image/vnd.microsoft.icon'
    )


if __name__ == "__main__":
    app.run(debug=True)
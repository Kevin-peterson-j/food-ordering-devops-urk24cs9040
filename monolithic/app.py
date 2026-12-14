from flask import Flask, request, redirect, render_template_string
import sqlite3

app = Flask(__name__)

# Shared Database
def init_db():
    with sqlite3.connect("food.db") as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer TEXT,
                food TEXT,
                price INTEGER,
                status TEXT
            )
        """)

init_db()

# Restaurant and Food Menu Module
menu = {
    "Biryani": 150,
    "Pizza": 250,
    "Burger": 120,
    "Fried Rice": 130,
    "Dosa": 60
}

# Frontend and User Module
@app.route("/")
def home():
    return render_template_string("""
    <html>
    <head>
        <title>Food Ordering System</title>
        <style>
            body {
                font-family: Arial;
                background: #f0f2f5;
                text-align: center;
                padding: 40px;
            }
            .container {
                background: white;
                max-width: 550px;
                margin: auto;
                padding: 30px;
                border-radius: 15px;
            }
            input, select, button {
                padding: 12px;
                margin: 8px;
                width: 80%;
            }
            button {
                background: #e85d04;
                color: white;
                border: none;
                border-radius: 5px;
                cursor: pointer;
            }
            a { color: #e85d04; }
        </style>
    </head>
    <body>
        <h4>URK24CS9040</h4>
        <div class="container">
            <h1>Online Food Ordering System</h1>
            <h3>Flask Monolithic Architecture</h3>
            <p>Welcome to Kevin's Restaurant</p>

            <form action="/order" method="POST">
                <input name="customer"
                       placeholder="Customer Name" required>

                <select name="food">
                    {% for food, price in menu.items() %}
                    <option value="{{ food }}">
                        {{ food }} - Rs.{{ price }}
                    </option>
                    {% endfor %}
                </select>

                <button type="submit">Place Order</button>
            </form>

            <a href="/orders">View All Orders</a>
        </div>
    </body>
    </html>
    """, menu=menu)


# Order and Simulated Payment Module
@app.route("/order", methods=["POST"])
def order():
    customer = request.form.get("customer", "").strip()
    food = request.form.get("food")

    if not customer or food not in menu:
        return "Invalid order", 400

    price = menu[food]

    with sqlite3.connect("food.db") as db:
        db.execute("""
            INSERT INTO orders
            (customer, food, price, status)
            VALUES (?, ?, ?, ?)
        """, (customer, food, price, "Preparing"))

    return render_template_string("""
        <center>
            <h4>URK24CS9040</h4>
            <h1>Order Placed Successfully!</h1>
            <h3>Customer: {{ customer }}</h3>
            <p>Food: {{ food }}</p>
            <p>Amount: Rs.{{ price }}</p>
            <p>Payment: Demo payment successful</p>
            <p>Status: Preparing</p>
            <a href="/">Order Again</a><br><br>
            <a href="/orders">Track Orders</a>
        </center>
    """, customer=customer, food=food, price=price)


# Delivery and Order Tracking Module
@app.route("/orders")
def orders():
    with sqlite3.connect("food.db") as db:
        records = db.execute(
            "SELECT * FROM orders ORDER BY id DESC"
        ).fetchall()

    return render_template_string("""
        <center>
            <h4>URK24CS9040</h4>
            <h1>Order Tracking</h1>

            <table border="1" cellpadding="12">
                <tr>
                    <th>Order ID</th>
                    <th>Customer</th>
                    <th>Food</th>
                    <th>Price</th>
                    <th>Status</th>
                </tr>

                {% for row in records %}
                <tr>
                    {% for value in row %}
                    <td>{{ value }}</td>
                    {% endfor %}
                </tr>
                {% endfor %}
            </table>

            <br>
            <a href="/">Back to Home</a>
        </center>
    """, records=records)


if __name__ == "__main__":
    app.run(port=8000)


from flask import Flask, render_template, request, redirect, url_for, session
from models import db, User, Product, CartItem

app = Flask(__name__)
app.secret_key = "secret123"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

@app.route("/")
def home():
    products = Product.query.all()
    return render_template("index.html", products=products)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = User.query.filter_by(
            username=request.form["username"],
            password=request.form["password"]
        ).first()
        if user:
            session["user_id"] = user.id
            return redirect(url_for("dashboard"))
    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        user = User(
            username=request.form["username"],
            password=request.form["password"]
        )
        db.session.add(user)
        db.session.commit()
        return redirect(url_for("login"))
    return render_template("register.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))

@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("login"))
    return render_template("dashboard.html")

@app.route("/add-to-cart/<int:pid>")
def add_to_cart(pid):
    if "user_id" not in session:
        return redirect(url_for("login"))

    item = CartItem(user_id=session["user_id"], product_id=pid)
    db.session.add(item)
    db.session.commit()
    return redirect(url_for("view_cart"))

@app.route("/cart")
def view_cart():
    if "user_id" not in session:
        return redirect(url_for("login"))

    items = CartItem.query.filter_by(user_id=session["user_id"]).all()
    return render_template("cart.html", items=items)

@app.route("/remove/<int:item_id>")
def remove_item(item_id):
    item = CartItem.query.get(item_id)
    if item:
        db.session.delete(item)
        db.session.commit()
    return redirect(url_for("view_cart"))

@app.route("/checkout")
def checkout():
    CartItem.query.delete()
    db.session.commit()
    return "Order placed successfully"

@app.route("/products")
def products():
    return {"products": [p.name for p in Product.query.all()]}

@app.route("/profile")
def profile():
    return "User Profile"

@app.route("/contact")
def contact():
    return "support@shop.com"

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=5000)

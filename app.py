from flask import Flask, render_template

app = Flask(__name__)

products = [
    {
        "name": "Đồng Hồ Luxury",
        "price": "500.000đ",
        "image": "watch.jpg"
    },

    {
        "name": "Túi Xách Cao Cấp",
        "price": "1.200.000đ",
        "image": "bag.jpg"
    },

    {
        "name": "Nước Hoa Dior",
        "price": "900.000đ",
        "image": "perfume.jpg"
    }
]

@app.route("/")
def home():
    return render_template("index.html",
                           products=products)

if __name__ == "__main__":
    app.run(debug=True)
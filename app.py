from flask import Flask,jsonify
import os

app = Flask(__name__)

#grocery products 
products = [
      {"id": 1, "name": "Rise", "price": 60},
      {"id": 2, "name": "Milk", "price": 30},
      {"id": 3, "name": "Sugar", "price": 45},
      {"id": 4, "name": "Tomatoes", "price": 40},
      {"id": 5, "name": "Potatoes", "price": 35},
]

cart = []
order = []

#Home page 
@app.route("/")
def home():
    return """
    <h1>ONLINE GROCERY DELIVIRY</h1>
    <h2>Welcome to Grocery Store </h2>
    <p>Python Flask Cloud Application</P>
    <a href="/product">View Products</a><br><br>
    <a href="/cart">View Cart</a><br><br>
    <a href="/orders">Plase Order</a>
    """
#view products
@app.route("/products")
def view_products():
    return jsonify(products)

#Add rice to care
@app.route("/cart")
def view_cart():
    cart.append(products[0])
    return jsonify({
      "message":"Rise added to cart",
      "cart": cart
    })
#Plase order
@app.route("/orders")
def view_order():

   if not cart:
      return jsonify({"message": "cast is empty"})
   total = sum(item["price"]for item in cart)
  
   order = {
       "order_id": len(orders) + 1,
       "total": total,
       "status": "Order Confirmed"
   }
   
   orders.append(order)
   cart.clear()
   
   return jsonify(order)

#Run application
if __name__== "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT",5000))
    )

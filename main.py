from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///payment.db'
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100))

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    price = db.Column(db.Float)

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer)
    total_price = db.Column(db.Float)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Payment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer)
    status = db.Column(db.String(50))

def create_order(user_id, products):
    total = sum([p.price for p in products])

    order = Order(
        user_id=user_id,
        total_price=total
    )

    db.session.add(order)
    db.session.commit()

    payment = Payment(
        order_id=order.id,
        status="pending"
    )

    db.session.add(payment)
    db.session.commit()

    return order.id

with app.app_context():
    db.create_all()

    p1 = Product(name="Phone", price=500)
    p2 = Product(name="Mouse", price=50)

    db.session.add_all([p1, p2])
    db.session.commit()

    print(create_order(1, [p1, p2]))

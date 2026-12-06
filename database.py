from sqlalchemy.orm import Session
from sqlalchemy import select
from connect_db import engine
from models import User, Order, Item, Product
import datetime
from flask import jsonify 

session = Session(bind=engine)

def login(usernameInput, passwordInput):

    userData = session.query(User).filter_by(username=usernameInput, password=passwordInput).first()
    print(userData)

    if userData:
        return True
    else:
        return False


def register(username_input, password_input, phoneNumber_input, email_input):

    newUser = User(
        username = username_input,
        password = password_input,
        phoneNumber = phoneNumber_input,
        email = email_input
    )
    session.add_all([newUser])
    session.commit()

def getOrdersFromUser(username):
    statement = select(Order).join(Order.user).where(User.username == username)
    orders = session.scalars(statement)
    return orders

def getProduct():
    product = session.query(Product).filter_by(avaible="true")
    return product

def getUserId(username):
    user = session.query(User).filter_by(username=username).first()
    return user.id

def createOrder(username, deliveryTimeInput):
    userId = getUserId(username)
    date = datetime.datetime.now()

    today = datetime.date.today()

    time = datetime.datetime.strptime(deliveryTimeInput, "%H:%M").time()
    deliveryTime = datetime.datetime.combine(today, time)

    newOrder = Order(
        date = date,
        user_id=userId,
        deliveryTime=deliveryTime
    )
    session.add_all([newOrder])
    session.commit()
    return newOrder.id

def createItems(idOrder, items):
    for item in items:
        product = session.query(Product).filter_by(id=item["product_id"]).first()
        nameProduct = product.name
        priceProduct = product.price
        quantityProduct = item["quantity"]

        newItem = Item(
            order_id=idOrder,
            product=nameProduct,
            price=priceProduct,
            quantity=quantityProduct
        )
        session.add_all([newItem])
        session.commit()
        
        print(item["product_id"], " quantità: ", item["quantity"])

def isAdmin(username):
    checkUser = session.query(User).filter_by(username=username, role="admin").first()
    if checkUser == None:
        return False
    else:
        return True

def getAllOrders():
    orders = session.query(Order)
    return orders

def getOverAllOrders(orders):
    # crea un dict con le somme di tutti i prodotti dai vari ordini, restituisce anche il valore totale dei prezzi
    totalItem = {}
    total = 0
    for order in orders:
        items = order.items
        for item in items:
            quantity = item.quantity

            total += (item.price * quantity)

            if item.product in totalItem:
                totalItem[item.product] += quantity 
            else:
                totalItem[item.product] = quantity  

    total = round(total, 2)
    return totalItem, total


def getFilterOrders(startTime, endTime, state):
    # converte gli orari in formato datetime, combina la data di oggi (today) e gli orari convertiti in _time
    today = datetime.date.today()
    if(startTime == "" or endTime == ""):
        return jsonify({"error" : "Orario non valido "})
    startTime = datetime.datetime.strptime(startTime, "%H:%M").time()
    startTime = datetime.datetime.combine(today, startTime)
    startTime = datetime.datetime.strftime(startTime, "%Y-%m-%d %H:%M:%S")

    endTime = datetime.datetime.strptime(endTime, "%H:%M").time()
    endTime = datetime.datetime.combine(today, endTime)
    endTime = datetime.datetime.strftime(endTime, "%Y-%m-%d %H:%M:%S")

    filterOrders = session.query(Order).filter(Order.deliveryTime.between(startTime, endTime), Order.state == state).all()
    
    return filterOrders

def changeOrderState(orderId, newState):
    order = session.query(Order).filter_by(id=orderId).first()
    if order == None:
        return jsonify({"error" : "Ordine inesistente"})
    else: 
        order.state = newState
        session.commit()
    return jsonify({"status": "success", "newState": newState})

def getAllProduct():
    products = session.query(Product)
    return products

def updateProduct(idProduct, newName, newPrice, newAvaible):
    product = session.query(Product).filter_by(id=idProduct).first()
    if product == None:
        return False
    product.name = newName
    product.price = newPrice
    product.avaible = newAvaible
    session.commit()
    return True

def newProduct(newName, newPrice, newAvaible):
    product = Product(
        name = newName,
        price = newPrice,
        avaible = newAvaible
        )
    try:
        session.add_all([product])
        session.commit()
        return True
    except:
        return False

def delateProduct(_id):
    try:
        product = session.query(Product).filter_by(id=_id).first()
        if product == None:
            return False
        session.delete(product)
        session.commit()
        return True
    except:
        return False

# comment = session.query(Comment).filter_by(id=1).first()
# session.delete(comment)
# session.commit()
from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import database
import utility

app = Flask(__name__)
app.secret_key = "chiaveComplessaDaNascondere"

# ----------------------- HOMEPAGE ------------------------------
@app.route("/", methods=['POST', 'GET'])
def homepage():
    return render_template("homepage.html")

# -------------------------- LOGIN ------------------------------
@app.route("/login", methods=['POST', 'GET'])
def login():
    if request.method == "POST":
        username_input = request.form.get("username")
        password_input = request.form.get("password")
        try:
            if database.login(username_input, password_input):
                session['username'] = username_input
                return(redirect(url_for("dashboard")))
        except Exception:
            print("Error: ", Exception)

    return render_template("login.html")

# -------------------------- REGISTER ----------------------------
@app.route("/register", methods=['POST', 'GET'])
def register():
    if request.method == "POST":
        username_input = request.form.get("username")
        password_input = request.form.get("password")
        phoneNumber_input = request.form.get("phoneNumber")
        email_input = request.form.get("email")

        if(utility.usernameCheck(username_input) & utility.phoneNumberCheck(phoneNumber_input) & utility.emailCheck(email_input) & utility.passwordCheck(password_input)):
            try:
                database.register(username_input, password_input, phoneNumber_input, email_input)
                return(redirect(url_for("login")))
            except:
                print("\n\n***/ DATABASE ERROR /***\n\n")
        else:
            print("  !! NOT VALID data for register !!")
    return render_template("register.html")

# -------------------------- USER DASHBOARD ----------------------
@app.route("/dashboard", methods=['POST', 'GET'])
def dashboard():
    if 'username' not in session:
        return redirect(url_for("login"))
    
    if database.isAdmin(session['username']):
         return redirect(url_for("adminDashboard"))

    if request.method == "POST":
        pass

    try:
        result = database.getOrdersFromUser(session["username"])
    except Exception:
        result = None

    return render_template("dashboard.html", order = result)

# -------------------------- ADMIN DASHBOARD ---------------------
@app.route("/adminDashboard", methods=['GET','POST'])
def adminDashboard():
    if ('username' not in session):
            return redirect(url_for("login"))
    else:
        if database.isAdmin(session['username']):
            pass
        else:
            return redirect(url_for("login"))

    if request.method == "POST":
        pass

    allOrders = database.getAllOrders()
    overAllOrders, total = database.getOverAllOrders(allOrders)
    
    return render_template("adminDashboard.html", allOrders = allOrders, overAllOrders = overAllOrders, total = total)

# -------------------------- ORDER -----------------------------
@app.route("/order", methods=['POST','GET'])
def order():
    if 'username' not in session:
            return redirect(url_for("login"))
    
    if request.method == "POST":
        data = request.get_json()
        deliveryTime = data.get("deliveryTime")
        items = data.get("items", [])       # +sicuro usare get() che provare ad estrarre direttamente data["items"], al massimo restituisce lista vuota

        if not items:
            return jsonify({"error": "itemsError","message": "Nessun Items selezionato"}), 400 # status code http 400 : BAD REQUEST

        elif not deliveryTime:
            return jsonify({"error": "notTimeError","message": "Nessun orario selezionato"}), 400 # status code http 400 : BAD REQUEST

        elif not utility.isOkDeliveryTime(deliveryTime):
            return jsonify({"error": "timeError","message": "Orario selezionato non valido"}), 400 # status code http 400 : BAD REQUEST
        
        else:
            # creazione ordine in Order
            idOrder = database.createOrder(username=session["username"], deliveryTimeInput=deliveryTime)
            database.createItems(idOrder=idOrder, items=items)
            return jsonify({"status": "Ordine accettato"})

    product = database.getProduct()
    return render_template("order.html", product=product)

# -------------------------- KITCHEN -----------------------------
@app.route("/kitchen", methods=['POST','GET'])
def kitchen():
    if ('username' not in session):
                return redirect(url_for("login"))
    else:
        if not database.isAdmin(session['username']):
            return redirect(url_for("login"))
        
    result = []
    overAllOrders = []
    info = ""

    if request.method == "POST":
        start = request.form.get("startTime")
        end = request.form.get("endTime")
        if not start or not end:
            info = "Selezionare un orario per visualizzare gli ordini !"
        else:
            result = database.getFilterOrders(start, end, "in attesa")
            if not result:
                info = f"Nessun ordine nell'intervallo scelto! Intervallo: {start} => {end}"
            else:
                overAllOrders, total = database.getOverAllOrders(result)
                info = f"Ordini IN ATTESA in consegna tra le {start} e le {end}"

    return render_template("kitchen.html", result = result, overAllOrder= overAllOrders, info=info)

# ------------------------------- CASH--------------------------
@app.route("/cash", methods=['POST', 'GET'])
def cash():
    if ('username' not in session):
                     return redirect(url_for("login"))
    else:
        if not database.isAdmin(session['username']):
            return redirect(url_for("login"))

    result = []
    info = ""
        
    if request.method == 'POST':
        start = request.form.get("startTime")
        end = request.form.get("endTime")

        if not start or not end:
            info = "Selezionare un orario per visualizzare gli ordini !"
        else:
            result = database.getFilterOrders(start, end, "Da ritirare")
            if not result:
                info = f"Nessun ordine in consegna nell'intervallo scelto! Intervallo: {start} => {end}"
            else:
                info = f"Ordini DA RITIRARE tra le {start} e le {end}"

    return render_template("cash.html", info = info, result= result)

# ------------------------------- Dashboard menu--------------------------
@app.route("/menuManager", methods=['POST','GET'])
def menuManager():
    if ('username' not in session):
        return redirect(url_for("login"))
    else:
        if not database.isAdmin(session['username']):
            return redirect(url_for("login"))

    products = database.getAllProduct()
    return render_template("menuManager.html", products=products)


# Endpoint senza pagine html*******************************************************************

# -------------------------- LOGOUT -----------------------------
@app.route("/logout", methods=['POST','GET'])
def logout():
    session.pop('username', None)
    return redirect(url_for("login"))

# -------------------------- changeOrderState -----------------------------
@app.route("/changeOrderState/<int:orderId>/<string:newState>", methods=['POST'])
def changeOrderState(orderId, newState):
    if ('username' not in session):
            return redirect(url_for("login"))
    else:
        if not database.isAdmin(session['username']):
            return redirect(url_for("login"))
         
    return database.changeOrderState(orderId, newState)


# -------------------------- update Product -----------------------------
@app.route("/saveProductChanges/<int:id>/<string:newName>/<newPrice>/<string:newAvaible>", methods=['POST'])
def saveProductChanges(id, newName, newPrice, newAvaible):
    if ('username' not in session):
                return redirect(url_for("login"))
    else:
        if not database.isAdmin(session['username']):
            return redirect(url_for("login"))

    newPrice = float(newPrice)

    if newAvaible == "True":
        newAvaible = True
    else:
        newAvaible = False

    if database.updateProduct(id, newName, newPrice, newAvaible):
        return jsonify({"status": "success"})
    else:
        return jsonify({"status": "failed", "message": "Prodotto non trovato"})

# -------------------------- new Product -----------------------------
@app.route("/newProduct/<string:newName>/<newPrice>/<string:newAvaible>", methods=['POST'])
def newProduct(newName, newPrice, newAvaible):
    if ('username' not in session):
                return redirect(url_for("login"))
    else:
        if not database.isAdmin(session['username']):
            return redirect(url_for("login"))

    newPrice = float(newPrice)

    if newAvaible == "True":
        newAvaible = True
    else:
        newAvaible = False

    if database.newProduct(newName, newPrice, newAvaible):
        return jsonify({"status": "success"})
    else:
        return jsonify({"status": "failed", "message": "Errore nella creazione del prodotto"})

# -------------------------- delate Product -----------------------------
@app.route("/delateProduct/<int:id>", methods=['POST'])
def delateProduct(id):
    if ('username' not in session):
                    return redirect(url_for("login"))
    else:
        if not database.isAdmin(session['username']):
            return redirect(url_for("login"))
    
    if database.delateProduct(id):
        return jsonify({"status": "success"})
    else:
        return jsonify({"status": "failed", "message": "Errore nel'eliminazione del prodotto"})

#################################################################
if __name__ == "__main__":
    app.run(debug=True)

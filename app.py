from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = "speakbasket_secret_key"

profile_data = {}
cart_items = {}
DB_NAME = "speakbasket.db"

# ---------------- DEFAULT HOME PRODUCTS ----------------
home_products = [
    {"name": "Rice", "price": 60, "old_price": 75, "qty": "1 kg", "image": "Rice.jpeg", "expiry": "Fresh"},
    {"name": "Wheat", "price": 45, "old_price": 55, "qty": "1 kg", "image": "Wheat.jpeg", "expiry": "Fresh"},
    {"name": "Moong Dal", "price": 90, "old_price": 110, "qty": "500 g", "image": "Moong_Dal.jpeg", "expiry": "Fresh"},
    {"name": "Toor Dal", "price": 110, "old_price": 130, "qty": "500 g", "image": "Toor_Dal.jpeg", "expiry": "Fresh"},
    {"name": "Sugar", "price": 42, "old_price": 50, "qty": "1 kg", "image": "Sugar.jpeg", "expiry": "Fresh"},
    {"name": "Salt", "price": 20, "old_price": 25, "qty": "1 kg", "image": "Salt.jpeg", "expiry": "Fresh"},
]

# ---------------- VEGGIES ----------------
veggies_products = [
    {"name": "Onion", "price": 30, "old_price": 40, "qty": "1 kg", "image": "onion.jpeg", "expiry": "Fresh"},
    {"name": "Potato", "price": 28, "old_price": 35, "qty": "1 kg", "image": "potato.jpeg", "expiry": "Fresh"},
    {"name": "Tomato", "price": 25, "old_price": 32, "qty": "1 kg", "image": "tomato.jpeg", "expiry": "Use Quickly"},
    {"name": "Carrot", "price": 40, "old_price": 50, "qty": "500 g", "image": "carrot.jpeg", "expiry": "Fresh"},
    {"name": "Cabbage", "price": 35, "old_price": 45, "qty": "1 pc", "image": "cabbage.jpeg", "expiry": "Fresh"},
    {"name": "Brinjal", "price": 30, "old_price": 38, "qty": "500 g", "image": "brinjal.jpeg", "expiry": "Use Quickly"},
    {"name": "Capsicum", "price": 50, "old_price": 62, "qty": "500 g", "image": "capsicum.jpeg", "expiry": "Fresh"},
    {"name": "Spinach", "price": 20, "old_price": 28, "qty": "1 bunch", "image": "spinach.jpeg", "expiry": "Use Quickly"},
]

# ---------------- FRUITS ----------------
fruits_products = [
    {"name": "Banana", "price": 40, "old_price": 50, "qty": "6 pcs", "image": "banana.jpeg", "expiry": "Use Quickly"},
    {"name": "Apple", "price": 120, "old_price": 140, "qty": "1 kg", "image": "apple.jpeg", "expiry": "Fresh"},
    {"name": "Orange", "price": 80, "old_price": 95, "qty": "1 kg", "image": "orange.jpeg", "expiry": "Fresh"},
    {"name": "Watermelon", "price": 50, "old_price": 65, "qty": "1 pc", "image": "watermelon.jpeg", "expiry": "Fresh"},
    {"name": "Mango", "price": 90, "old_price": 110, "qty": "1 kg", "image": "mango.jpeg", "expiry": "Use Quickly"},
    {"name": "Papaya", "price": 45, "old_price": 58, "qty": "1 pc", "image": "papaya.jpeg", "expiry": "Use Quickly"},
    {"name": "Pomegranate", "price": 140, "old_price": 165, "qty": "500 g", "image": "pomegranate.jpeg", "expiry": "Fresh"},
    {"name": "Guava", "price": 60, "old_price": 75, "qty": "500 g", "image": "guava.jpeg", "expiry": "Fresh"},
]

# ---------------- NEW LAUNCHES ----------------
new_launch_products = [
    {"name": "Organic Honey", "price": 150, "old_price": 180, "qty": "250 ml", "image": "honey.jpeg", "expiry": "Fresh"},
    {"name": "Herbal Tea", "price": 120, "old_price": 145, "qty": "1 box", "image": "herbal_tea.jpeg", "expiry": "Fresh"},
    {"name": "Granola", "price": 180, "old_price": 210, "qty": "500 g", "image": "granola.jpeg", "expiry": "Fresh"},
    {"name": "Peanut Butter", "price": 160, "old_price": 190, "qty": "300 g", "image": "peanut_butter.jpeg", "expiry": "Fresh"},
    {"name": "Oats Drink", "price": 90, "old_price": 110, "qty": "1 litre", "image": "oats_drink.jpeg", "expiry": "Use Quickly"},
    {"name": "Protein Bar", "price": 70, "old_price": 85, "qty": "2 pcs", "image": "protein_bar.jpeg", "expiry": "Fresh"},
    {"name": "Dry Fruit Mix", "price": 220, "old_price": 250, "qty": "250 g", "image": "dryfruit_mix.jpeg", "expiry": "Fresh"},
    {"name": "Seed Mix", "price": 130, "old_price": 155, "qty": "200 g", "image": "seed_mix.jpeg", "expiry": "Fresh"},
]

# ---------------- MOOD PRODUCTS ----------------
mood_products = {
    "stress": [
        {"name": "Herbal Tea", "price": 120, "old_price": 145, "qty": "1 box", "image": "herbal_tea.jpeg", "expiry": "Fresh"},
        {"name": "Organic Honey", "price": 150, "old_price": 180, "qty": "250 ml", "image": "honey.jpeg", "expiry": "Fresh"},
        {"name": "Banana", "price": 40, "old_price": 50, "qty": "6 pcs", "image": "banana.jpeg", "expiry": "Use Quickly"},
        {"name": "Green Tea", "price": 95, "old_price": 115, "qty": "1 box", "image": "green_tea.jpeg", "expiry": "Fresh"},
        {"name": "Almonds", "price": 180, "old_price": 210, "qty": "250 g", "image": "almonds.jpeg", "expiry": "Fresh"},
        {"name": "Oats Drink", "price": 90, "old_price": 110, "qty": "1 litre", "image": "oats_drink.jpeg", "expiry": "Use Quickly"},
        {"name": "Dark Chocolate", "price": 85, "old_price": 105, "qty": "1 pack", "image": "dark_chocolate.jpeg", "expiry": "Fresh"},
        {"name": "Chamomile Tea", "price": 140, "old_price": 165, "qty": "1 box", "image": "chamomile_tea.jpeg", "expiry": "Fresh"},
    ],
    "happy": [
        {"name": "Mango", "price": 90, "old_price": 110, "qty": "1 kg", "image": "mango.jpeg", "expiry": "Use Quickly"},
        {"name": "Orange", "price": 80, "old_price": 95, "qty": "1 kg", "image": "orange.jpeg", "expiry": "Fresh"},
        {"name": "Apple", "price": 120, "old_price": 140, "qty": "1 kg", "image": "apple.jpeg", "expiry": "Fresh"},
        {"name": "Ice Cream", "price": 110, "old_price": 130, "qty": "1 tub", "image": "ice_cream.jpeg", "expiry": "Use Quickly"},
        {"name": "Chocolate Milk", "price": 60, "old_price": 75, "qty": "1 bottle", "image": "chocolate_milk.jpeg", "expiry": "Fresh"},
        {"name": "Strawberry Yogurt", "price": 70, "old_price": 85, "qty": "1 cup", "image": "strawberry_yogurt.jpeg", "expiry": "Fresh"},
        {"name": "Cookies", "price": 45, "old_price": 55, "qty": "1 pack", "image": "cookies.jpeg", "expiry": "Fresh"},
        {"name": "Cupcake", "price": 80, "old_price": 95, "qty": "2 pcs", "image": "cupcake.jpeg", "expiry": "Fresh"},
    ],
    "comfort": [
        {"name": "Peanut Butter", "price": 160, "old_price": 190, "qty": "300 g", "image": "peanut_butter.jpeg", "expiry": "Fresh"},
        {"name": "Granola", "price": 180, "old_price": 210, "qty": "500 g", "image": "granola.jpeg", "expiry": "Fresh"},
        {"name": "Oats Drink", "price": 90, "old_price": 110, "qty": "1 litre", "image": "oats_drink.jpeg", "expiry": "Use Quickly"},
        {"name": "Soup", "price": 75, "old_price": 90, "qty": "1 pack", "image": "soup.jpeg", "expiry": "Fresh"},
        {"name": "Coffee", "price": 140, "old_price": 165, "qty": "1 jar", "image": "coffee.jpeg", "expiry": "Fresh"},
        {"name": "Bread", "price": 40, "old_price": 50, "qty": "1 loaf", "image": "bread.jpeg", "expiry": "Use Quickly"},
        {"name": "Butter", "price": 65, "old_price": 80, "qty": "100 g", "image": "butter.jpeg", "expiry": "Fresh"},
        {"name": "Hot Chocolate", "price": 150, "old_price": 175, "qty": "1 box", "image": "hot_chocolate.jpeg", "expiry": "Fresh"},
    ]
}

# ---------------- SEASONAL PRODUCTS ----------------
seasonal_products = {
    "summer": [
        {"name": "Mango", "price": 90, "old_price": 110, "qty": "1 kg", "image": "mango.jpeg", "expiry": "Use Quickly"},
        {"name": "Watermelon", "price": 50, "old_price": 65, "qty": "1 pc", "image": "watermelon.jpeg", "expiry": "Fresh"},
        {"name": "Orange Juice", "price": 85, "old_price": 100, "qty": "1 bottle", "image": "orange_juice.jpeg", "expiry": "Fresh"},
        {"name": "Ice Cream", "price": 110, "old_price": 130, "qty": "1 tub", "image": "ice_cream.jpeg", "expiry": "Use Quickly"},
        {"name": "Lemon Juice", "price": 40, "old_price": 50, "qty": "1 bottle", "image": "lemon_juice.jpeg", "expiry": "Fresh"},
        {"name": "Coconut Water", "price": 50, "old_price": 60, "qty": "1 pc", "image": "coconut_water.jpeg", "expiry": "Fresh"},
        {"name": "Papaya", "price": 45, "old_price": 58, "qty": "1 pc", "image": "papaya.jpeg", "expiry": "Use Quickly"},
        {"name": "Cold Coffee", "price": 70, "old_price": 85, "qty": "1 bottle", "image": "cold_coffee.jpeg", "expiry": "Fresh"},
    ],
    "rainy": [
        {"name": "Tea", "price": 60, "old_price": 75, "qty": "1 box", "image": "tea.jpeg", "expiry": "Fresh"},
        {"name": "Coffee", "price": 140, "old_price": 165, "qty": "1 jar", "image": "coffee.jpeg", "expiry": "Fresh"},
        {"name": "Soup", "price": 75, "old_price": 90, "qty": "1 pack", "image": "soup.jpeg", "expiry": "Fresh"},
        {"name": "Bhujia", "price": 35, "old_price": 45, "qty": "1 pack", "image": "bhujia.jpeg", "expiry": "Fresh"},
        {"name": "Biscuits", "price": 30, "old_price": 40, "qty": "1 pack", "image": "biscuits.jpeg", "expiry": "Fresh"},
        {"name": "Corn", "price": 40, "old_price": 50, "qty": "2 pcs", "image": "corn.jpeg", "expiry": "Fresh"},
        {"name": "Pakoda Mix", "price": 55, "old_price": 70, "qty": "1 pack", "image": "pakoda_mix.jpeg", "expiry": "Fresh"},
        {"name": "Maggi", "price": 25, "old_price": 35, "qty": "2 packs", "image": "maggi.jpeg", "expiry": "Fresh"},
    ],
    "winter": [
        {"name": "Hot Chocolate", "price": 150, "old_price": 175, "qty": "1 box", "image": "hot_chocolate.jpeg", "expiry": "Fresh"},
        {"name": "Soup", "price": 75, "old_price": 90, "qty": "1 pack", "image": "soup.jpeg", "expiry": "Fresh"},
        {"name": "Coffee", "price": 140, "old_price": 165, "qty": "1 jar", "image": "coffee.jpeg", "expiry": "Fresh"},
        {"name": "Almonds", "price": 180, "old_price": 210, "qty": "250 g", "image": "almonds.jpeg", "expiry": "Fresh"},
        {"name": "Dates", "price": 120, "old_price": 145, "qty": "250 g", "image": "dates.jpeg", "expiry": "Fresh"},
        {"name": "Peanut Chikki", "price": 50, "old_price": 60, "qty": "1 pack", "image": "peanut_chikki.jpeg", "expiry": "Fresh"},
        {"name": "Ginger Tea", "price": 90, "old_price": 110, "qty": "1 box", "image": "ginger_tea.jpeg", "expiry": "Fresh"},
        {"name": "Honey", "price": 150, "old_price": 180, "qty": "250 ml", "image": "honey.jpeg", "expiry": "Fresh"},
    ]
}

# ---------------- MULTI-LANGUAGE SEARCH MAP ----------------
PRODUCT_KEYWORDS = {
    "rice": ["rice", "chawal", "चावल", "तांदूळ", "tandul"],
    "wheat": ["wheat", "गेहूं", "gehun", "गहू", "gahu"],
    "moong dal": ["moong dal", "moong", "मूंग", "मुग", "mug"],
    "toor dal": ["toor dal", "tur dal", "अरहर", "तूर", "tur"],
    "sugar": ["sugar", "चीनी", "chini", "साखर", "sakhar"],
    "salt": ["salt", "नमक", "namak", "मीठ", "mith"],
    "onion": ["onion", "प्याज", "pyaj", "कांदा", "kanda"],
    "potato": ["potato", "आलू", "aloo", "बटाटा", "batata"],
    "tomato": ["tomato", "टमाटर", "tamatar", "टोमॅटो"],
    "carrot": ["carrot", "गाजर", "gajar"],
    "cabbage": ["cabbage", "पत्ता गोभी", "patta gobhi", "कोबी", "kobi"],
    "brinjal": ["brinjal", "बैंगन", "baingan", "वांगे", "vange"],
    "capsicum": ["capsicum", "shimla mirch", "शिमला मिर्च", "ढोबळी मिरची", "dhobli mirchi"],
    "spinach": ["spinach", "पालक", "palak"],
    "banana": ["banana", "केला", "kela", "केळी", "keli"],
    "apple": ["apple", "सेब", "seb", "सफरचंद", "safarchand"],
    "orange": ["orange", "संतरा", "santra", "संत्रे", "santre"],
    "watermelon": ["watermelon", "तरबूज", "tarbooj", "कलिंगड", "kalingad"],
    "mango": ["mango", "आम", "aam", "आंबा", "amba"],
    "papaya": ["papaya", "पपीता", "papita", "पपई", "papai"],
    "pomegranate": ["pomegranate", "अनार", "anar", "डाळिंब", "dalimb"],
    "guava": ["guava", "अमरूद", "amrood", "पेरू", "peru"],
    "honey": ["honey", "शहद", "shahad", "मध", "madh"],
    "herbal tea": ["herbal tea", "tea", "चाय", "chai", "चहा", "chaha"],
    "granola": ["granola"],
    "peanut butter": ["peanut butter"],
    "oats drink": ["oats drink", "oats"],
    "protein bar": ["protein bar"],
    "dry fruit mix": ["dry fruit mix", "dry fruits", "सूखे मेवे", "सुकामेवा", "sukhamewa"],
    "seed mix": ["seed mix", "seeds", "बीज", "bija"],
    "ice cream": ["ice cream", "icecream", "आईस्क्रीम", "आइसक्रीम", "kulfi", "कुल्फी"]
}

# ---------------- DATABASE ----------------
def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT,
            phone TEXT,
            address TEXT,
            payment_method TEXT,
            upi_id TEXT,
            card_name TEXT,
            card_last4 TEXT,
            total_quantity INTEGER,
            total_price REAL,
            created_at TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER,
            product_name TEXT,
            quantity INTEGER,
            price REAL,
            subtotal REAL,
            FOREIGN KEY(order_id) REFERENCES orders(id)
        )
    """)

    conn.commit()
    conn.close()

# ---------------- HELPERS ----------------
def future_price(price):
    return round(price * 1.10, 2)

def add_future_price(items):
    out = []
    for item in items:
        p = item.copy()
        p["future_price"] = future_price(p["price"])
        out.append(p)
    return out

def all_products():
    data = []
    data.extend(home_products)
    data.extend(veggies_products)
    data.extend(fruits_products)
    data.extend(new_launch_products)
    return data

def normalize_query(user_query):
    q = user_query.lower().strip()

    ignore_words = [
        "i", "want", "need", "give", "me", "please",
        "mujhe", "chahiye", "do", "hai", "ek", "kilo",
        "mala", "pahije", "de", "hava", "aahe"
    ]

    words = q.split()
    cleaned_words = [w for w in words if w not in ignore_words]
    cleaned_query = " ".join(cleaned_words)

    matched_names = set()

    for product_name, keywords in PRODUCT_KEYWORDS.items():
        for word in keywords:
            if word.lower() in cleaned_query:
                matched_names.add(product_name)

    if not matched_names:
        return [cleaned_query]

    return list(matched_names)

def search_products(query):
    normalized_queries = normalize_query(query)
    results = []
    seen = set()

    for item in all_products():
        item_name = item["name"].lower()
        for nq in normalized_queries:
            if nq in item_name and item["name"] not in seen:
                p = item.copy()
                p["future_price"] = future_price(p["price"])
                results.append(p)
                seen.add(item["name"])
    return results

def cart_count_total():
    return sum(item["quantity"] for item in cart_items.values())

def cart_price_total():
    return sum(item["price"] * item["quantity"] for item in cart_items.values())

# ---------------- ROUTES ----------------
@app.route('/')
def home():
    query = request.args.get('search', '').strip()
    searched_products = search_products(query) if query else []

    return render_template(
        'index.html',
        home_products=add_future_price(home_products),
        category_products=[],
        category_title="Daily Grocery Essentials",
        active_category="home",
        searched_products=searched_products,
        search_query=query,
        profile=profile_data,
        cart_count=cart_count_total(),
        cart_total=cart_price_total(),
        cart_items=cart_items
    )

@app.route('/category/<cat_name>')
def category_view(cat_name):
    category_map = {
        "veggies": veggies_products,
        "fruits": fruits_products,
        "new_launches": new_launch_products
    }

    title_map = {
        "veggies": "Veggies",
        "fruits": "Fruits",
        "new_launches": "New Launches"
    }

    selected = category_map.get(cat_name, [])
    return render_template(
        'index.html',
        home_products=add_future_price(home_products),
        category_products=add_future_price(selected),
        category_title=title_map.get(cat_name, "Products"),
        active_category=cat_name,
        searched_products=[],
        search_query="",
        profile=profile_data,
        cart_count=cart_count_total(),
        cart_total=cart_price_total(),
        cart_items=cart_items
    )

@app.route('/dashboard')
def dashboard_page():
    return render_template('dashboard.html')

@app.route('/profile', methods=['GET', 'POST'])
def profile_page():
    global profile_data

    if request.method == 'POST':
        profile_data = {
            "name": request.form.get("name"),
            "phone": request.form.get("phone"),
            "email": request.form.get("email"),
            "address": request.form.get("address"),
            "city": request.form.get("city"),
            "pincode": request.form.get("pincode"),
            "gender": request.form.get("gender"),
            "mood": request.form.get("mood"),
            "season": request.form.get("season"),
            "notes": request.form.get("notes")
        }
        return redirect(url_for('home'))

    return render_template('profile.html', profile=profile_data)

@app.route('/cart')
def cart_page():
    return render_template(
        'cart.html',
        cart=list(cart_items.values()),
        total_quantity=cart_count_total(),
        total_price=cart_price_total()
    )

@app.route('/billing')
def billing_page():
    if not cart_items:
        flash("Your cart is empty.")
        return redirect(url_for('home'))

    return render_template(
        'billing.html',
        cart=list(cart_items.values()),
        total_quantity=cart_count_total(),
        total_price=cart_price_total(),
        profile=profile_data
    )

@app.route('/place_order', methods=['POST'])
def place_order():
    if not cart_items:
        flash("Your cart is empty.")
        return redirect(url_for('home'))

    customer_name = request.form.get('customer_name', '').strip()
    phone = request.form.get('phone', '').strip()
    address = request.form.get('address', '').strip()
    payment_method = request.form.get('payment_method', '').strip()

    upi_id = request.form.get('upi_id', '').strip()
    card_name = request.form.get('card_name', '').strip()
    card_number = request.form.get('card_number', '').strip()

    if not customer_name or not phone or not address or not payment_method:
        flash("Please fill all required billing fields.")
        return redirect(url_for('billing_page'))

    if payment_method == "UPI" and not upi_id:
        flash("Please enter UPI ID.")
        return redirect(url_for('billing_page'))

    card_last4 = ""
    if payment_method == "Card":
        if not card_name or not card_number:
            flash("Please enter cardholder name and card number.")
            return redirect(url_for('billing_page'))
        card_last4 = card_number[-4:] if len(card_number) >= 4 else card_number

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO orders (
            customer_name, phone, address, payment_method,
            upi_id, card_name, card_last4,
            total_quantity, total_price, created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        customer_name,
        phone,
        address,
        payment_method,
        upi_id if payment_method == "UPI" else "",
        card_name if payment_method == "Card" else "",
        card_last4 if payment_method == "Card" else "",
        cart_count_total(),
        cart_price_total(),
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    order_id = cur.lastrowid

    for item in cart_items.values():
        subtotal = item["price"] * item["quantity"]
        cur.execute("""INSERT INTO order_items (order_id, product_name, quantity, price, subtotal)
            VALUES (?, ?, ?, ?, ?)
        """, (
            order_id,
            item["name"],
            item["quantity"],
            item["price"],
            subtotal
        ))

    conn.commit()
    conn.close()

    cart_items.clear()
    flash(f"Order placed successfully. Order ID: {order_id}")
    return redirect(url_for('home'))

@app.route('/mood')
def mood_page():
    return render_template(
        'mood.html',
        mood_products={k: add_future_price(v) for k, v in mood_products.items()},
        cart_count=cart_count_total(),
        cart_total=cart_price_total()
    )

@app.route('/seasonal')
def seasonal_page():
    return render_template(
        'seasonal.html',
        seasonal_products={k: add_future_price(v) for k, v in seasonal_products.items()},
        cart_count=cart_count_total(),
        cart_total=cart_price_total()
    )

@app.route('/add/<section>/<product_name>')
def add_to_cart(section, product_name):
    section_map = {
        "home": home_products,
        "veggies": veggies_products,
        "fruits": fruits_products,
        "new_launches": new_launch_products,
        "mood_stress": mood_products["stress"],
        "mood_happy": mood_products["happy"],
        "mood_comfort": mood_products["comfort"],
        "seasonal_summer": seasonal_products["summer"],
        "seasonal_rainy": seasonal_products["rainy"],
        "seasonal_winter": seasonal_products["winter"]
    }

    source = section_map.get(section, [])
    for item in source:
        if item["name"] == product_name:
            if product_name in cart_items:
                cart_items[product_name]["quantity"] += 1
            else:
                cart_items[product_name] = item.copy()
                cart_items[product_name]["quantity"] = 1
            break

    return redirect(request.referrer or url_for('home'))

@app.route('/increase/<product_name>')
def increase_quantity(product_name):
    if product_name in cart_items:
        cart_items[product_name]["quantity"] += 1
    return redirect(request.referrer or url_for('cart_page'))

@app.route('/decrease/<product_name>')
def decrease_quantity(product_name):
    if product_name in cart_items:
        cart_items[product_name]["quantity"] -= 1
        if cart_items[product_name]["quantity"] <= 0:
            del cart_items[product_name]
    return redirect(request.referrer or url_for('cart_page'))

@app.route("/dashboard")
def dashboard():
    monthly_spending = [
        {"month": "Summer", "value": 420},
        {"month": "Monsoon", "value": 310},
        {"month": "Winter", "value": 520}
    ]

    product_demand = [
        {"name": "Rice", "value": 20},
        {"name": "Milk", "value": 15},
        {"name": "Snacks", "value": 25}
    ]

    seasonal_trends = [
        {"name": "Summer", "value": 18},
        {"name": "Monsoon", "value": 12},
        {"name": "Winter", "value": 22}
    ]

    mood_data = [
        {"name": "Happy", "value": 14},
        {"name": "Lazy", "value": 9},
        {"name": "Healthy", "value": 17}
    ]

    expiry_data = [
        {"name": "Fresh", "value": 15},
        {"name": "Near Expiry", "value": 5}
    ]

    return render_template(
        "dashboard.html",
        total_spending=1250,
        cart_count=8,
        monthly_spending=monthly_spending,
        product_demand=product_demand,
        seasonal_trends=seasonal_trends,
        mood_data=mood_data,
        expiry_data=expiry_data
    )


if __name__ == '__main__':
    init_db()
    app.run(debug=True)
import re
from tools import *
from data import products


def get_intent(question):
    q = question.lower()

    detail_words = [
        "details",
        "detail",
        "information",
        "info",
        "summary",
        "complete order",
        "everything",
        "show order",
        "show details",
        "full details",
        "its details",
        "show its details"
    ]

    arrival_words = [
        "when will it arrive",
        "when will my order arrive",
        "arrival",
        "eta",
        "expected delivery",
        "delivery date",
        "delivery time",
        "estimated delivery",
        "when is delivery"
    ]

    cheaper_words = [
        "cheaper",
        "budget",
        "lower price",
        "affordable",
        "alternative"
    ]

    track_words = [
        "track",
        "status",
        "where",
        "shipment",
        "parcel",
        "package",
        "delivery",
        "location"
    ]

    if any(word in q for word in detail_words):
        return "details"

    if any(word in q for word in arrival_words):
        return "arrival"

    if any(word in q for word in cheaper_words):
        return "cheaper"

    if any(word in q for word in track_words):
        return "track"

    return "unknown"


def predict_delay(order):

    if order["location"] == "Jaipur Hub":
        return "High", "Shipment stuck at transit hub", "85%"

    elif order["status"] == "In Transit":
        return "Medium", "High delivery volume", "55%"

    return "Low", "Shipment moving normally", "15%"


def run_agent(question, session_state):

    intent = get_intent(question)

    print(f"Detected Intent: {intent}")

    # Find order id
    order_match = re.search(r'ord-\d+', question.lower())

    # Conversation Memory
    if order_match:
        order_id = order_match.group().upper()
        session_state["last_order_id"] = order_id

    elif "last_order_id" in session_state:
        order_id = session_state["last_order_id"]

    else:
        order_id = None

    # CHEAPER ALTERNATIVE
    if intent == "cheaper":

        order = get_order("ORD-1002")

        if not order:
            return "❌ Order not found."

        product = get_product(order["product_id"])

        cheaper = []

        for pid, p in products.items():
            if p["price"] < product["price"]:
                cheaper.append(p)

        if not cheaper:
            return "❌ No cheaper alternatives found."

        best = cheaper[0]

        savings = product["price"] - best["price"]

        return f"""
## 💰 Cheaper Alternative Found

### Current Product

**{product['name']}**

Price: ₹{product['price']}

---

### Recommended Alternative

**{best['name']}**

Price: ₹{best['price']}

---

### Savings

💵 You save **₹{savings}**
"""

    # ORDER RELATED QUERIES
    if order_id and intent in ["track", "details", "arrival"]:

        order = get_order(order_id)

        if not order:
            return "❌ Sorry, I couldn't find that order."

        product = get_product(order["product_id"])

        # DELIVERY ESTIMATE
        if intent == "arrival":

            risk, reason, confidence = predict_delay(order)

            return f"""
## 📅 Delivery Estimate

**Order ID:** {order_id}

**Expected Delivery:** {order['delivery_date']}

**Current Status:** {order['status']}

**Current Location:** {order['location']}

### ⚠ Delay Prediction

**Risk Level:** {risk}

**Confidence:** {confidence}

**Reason:** {reason}
"""

        # ORDER DETAILS
        if intent == "details":

            return f"""
## 📦 Order Details

**Order ID:** {order_id}

**Customer:** {order['customer']}

**Product:** {product['name']}

**Price:** ₹{product['price']}

**Quantity:** {order['quantity']}

**Status:** {order['status']}

**Order Date:** {order['order_date']}

**Expected Delivery:** {order['delivery_date']}

**Current Location:** {order['location']}

**Payment Method:** {order['payment']}
"""

        # ORDER TRACKING
        risk, reason, confidence = predict_delay(order)

        return f"""
## 📦 Order Tracking

**Order ID:** {order_id}

**Status:** {order['status']}

**Current Location:** {order['location']}

**Expected Delivery:** {order['delivery_date']}

### Delivery Progress

✅ Order Placed

✅ Packed

✅ Shipped

🚚 In Transit

⬜ Delivered

### ⚠ Delay Prediction

**Risk Level:** {risk}

**Confidence:** {confidence}

**Reason:** {reason}
"""

    return """
## 🤖 I Can Help With

✅ Track Orders

✅ Order Details

✅ Delivery Estimates

✅ Cheaper Alternatives

### Example Questions

- Track ORD-1002
- Where is ORD-1002?
- Show details of ORD-1002
- Tell me everything about ORD-1002
- Show its details
- What is its status?
- When will it arrive?
- ETA for my order?
- Any cheaper alternative?
"""
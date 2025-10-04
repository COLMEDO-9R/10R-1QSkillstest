from pyscript import display, Element

# --- Cafe Info ---
restaurant_name = "My Melody Café"        
description_cafe = "You can try delicious My Melody themed desserts!" 
owner_name = "Cerinne Olmedo"                  
year_established = 2025                  
business_hours = "8:00 AM - 9:00 PM"         
has_delivery = True                          

# --- Menu & Prices ---
menu_prices = {
    "Strawberry Cake": 149.50,
    "Rose Latte": 120.00,
    "Cherry Pie": 135.75,
    "Vanilla Cupcake": 75.00, 
    "Birthday Cheesecake": 75.00,
    "Berry Smoothie": 70.00
}

def process_order():
    name = Element("cust_name").value
    contact = Element("cust_contact").value
    address = Element("cust_address").value

    selected_items = []
    for item in menu_prices.keys():
        element_id = item.lower().replace(" ", "").replace("berry", "smoothie" if "Smoothie" in item else "berry")
        # Match with HTML IDs
    selected_items = []
    if Element("cake").element.checked: selected_items.append("Strawberry Cake")
    if Element("latte").element.checked: selected_items.append("Rose Latte")
    if Element("pie").element.checked: selected_items.append("Cherry Pie")
    if Element("cupcake").element.checked: selected_items.append("Vanilla Cupcake")
    if Element("cheesecake").element.checked: selected_items.append("Birthday Cheesecake")
    if Element("smoothie").element.checked: selected_items.append("Berry Smoothie")

    subtotal = sum(menu_prices[item] for item in selected_items)
    tax = subtotal * tax_rate
    total = subtotal + tax

    summary_html = f"""
    <p><b>Customer:</b> {name}</p>
    <p><b>Contact:</b> {contact}</p>
    <p><b>Address:</b> {address}</p>
    <p><b>Items Ordered:</b> {', '.join(selected_items) if selected_items else 'None'}</p>
    <p><b>Subtotal:</b> ₱{subtotal:.2f}</p>
    <p><b>Tax (8%):</b> ₱{tax:.2f}</p>
    <p><b>Total:</b> ₱{total:.2f}</p>
    """
    Element("summary").element.innerHTML = summary_html

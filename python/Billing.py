import mysql.connector as sql

# SQL connection to the database
db = sql.connect(
    host="localhost",
    user="root",
    password="Sabeen@786",
    database="campus_canteen"
)

cursor = db.cursor()

cursor.execute("SELECT * FROM Menu_Items WHERE available = TRUE")
items = cursor.fetchall()

print("\n===== CAMPUS CANTEEN MENU =====")

# Display available menu items
for item in items:
    print(item[0], item[1], "- Rs.", item[3])

customer_name = input("\nEnter Customer Name: ")

print("\nWelcome,", customer_name)

cart = []

while True:
    item_id = int(input("\nEnter Food Item ID: "))

    selected_item = None

    for item in items:
        if item[0] == item_id:
            selected_item = item
            break

    if selected_item:
        print("\nSelected Item:", selected_item[1])
        print("Price: Rs.", selected_item[3])

        quantity = int(input("Enter Quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

        total_price = selected_item[3] * quantity

        cart.append({
            "name": selected_item[1],
            "price": selected_item[3],
            "quantity": quantity,
            "total": total_price,
            "item_id": item_id
        })

        print("Item added to order!")

    else:
        print("Invalid Item ID")
        continue

    choice = input("\nAdd another item? (y/n): ").lower()

    if choice != "y":
        break

if cart:
    cursor.execute(
        "INSERT INTO Customers (customer_name) VALUES (%s)",
        (customer_name,)
    )

    customer_id = cursor.lastrowid

    grand_total = 0
    order_ids = []

# Insert order details into the Orders table
    for item in cart:
        cursor.execute(
            "INSERT INTO Orders (customer_id, item_id, quantity, total_price) VALUES (%s, %s, %s, %s)",
            (customer_id, item["item_id"], item["quantity"], item["total"])
        )

        order_ids.append(cursor.lastrowid)
        grand_total += item["total"]

    db.commit()
    
# Display the bill
    print("\n================================")
    print("       CAMPUS CANTEEN")
    print("================================")
    print("Customer:", customer_name)
    print("Order IDs:", order_ids)
    print("--------------------------------")

    for item in cart:
        print("Item:", item["name"])
        print("Price: Rs.", item["price"])
        print("Quantity:", item["quantity"])
        print("Total: Rs.", item["total"])
        print("--------------------------------")

    print("Grand Total: Rs.", grand_total)
    print("================================")
    print("       THANK YOU!")
    print("================================")

else:
    print("No items selected.")

db.close()

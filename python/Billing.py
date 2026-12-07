import mysql.connector as sql

db = sql.connect(
    host="localhost",
    user="root",
    password="hasu10@0107^!pg",
    database="campus_canteen"
)

cursor = db.cursor()

cursor.execute("SELECT * FROM Menu_Items WHERE available = TRUE")

items = cursor.fetchall()

print("\n===== CAMPUS CANTEEN MENU =====")

for item in items:
    print(item[0], item[1], "- Rs.", item[3])


customer_name = input("\nEnter Customer Name: ")

print("\nWelcome,", customer_name)



item_id = int(input("\nEnter Food Item ID: "))

selected_item = None

for item in items:
    if item[0] == item_id:
        selected_item = item
        break

if selected_item:
    print("\nSelected Item:", selected_item[1])
    print("Price: Rs.", selected_item[3])


    quantity = int(input("\nEnter Quantity: "))

    total_price = selected_item[3] * quantity

    cursor.execute("INSERT INTO Customers (customer_name) VALUES (%s)",(customer_name,))

    db.commit()

    customer_id = cursor.lastrowid

    print("\nCustomer Saved Successfully!")


    cursor.execute(
        "INSERT INTO Orders (customer_id, item_id, quantity, total_price) VALUES (%s, %s, %s, %s)",
        (customer_id, item_id, quantity, total_price)
    )

    db.commit()

    order_id = cursor.lastrowid

    print("Order Saved Successfully!")
    print("Order ID:", order_id)


    print("\n================================")
    print("       CAMPUS CANTEEN")
    print("================================")
    print("Order ID:", order_id)
    print("Customer:", customer_name)
    print("--------------------------------")
    print("Item:", selected_item[1])
    print("Price: Rs.", selected_item[3])
    print("Quantity:", quantity)
    print("--------------------------------")
    print("Total: Rs.", total_price)
    print("================================")
    print("       THANK YOU!")
    print("================================")


else:
    print("\nInvalid Item ID")


db.close()
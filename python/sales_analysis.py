import mysql.connector as sql
import matplotlib.pyplot as plt
# SQL connection
db = sql.connect(
    host="localhost",
    user="root",
    password="Sabeen@786",
    database="campus_canteen"
)

cursor = db.cursor()

# Query to fetch the total quantity sold for each food item
cursor.execute("""
    SELECT Menu_Items.item_name, SUM(Orders.quantity)
    FROM Orders
    INNER JOIN Menu_Items
    ON Orders.item_id = Menu_Items.item_id
    GROUP BY Menu_Items.item_name
    ORDER BY SUM(Orders.quantity) DESC
""")

results = cursor.fetchall()


item_names = [item[0] for item in results]
quantities = [item[1] for item in results]

plt.bar(item_names, quantities)

plt.title("Campus Canteen Sales Analysis")
plt.xlabel("Food Items")
plt.ylabel("Units Sold")

plt.xticks(rotation=30)
plt.tight_layout()
plt.show()


db.close()

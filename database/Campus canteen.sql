use campus_canteen;
SELECT
    Menu_Items.item_name,
    SUM(Orders.quantity) AS total_sold
FROM Orders
INNER JOIN Menu_Items
ON Orders.item_id = Menu_Items.item_id
GROUP BY Menu_Items.item_name
ORDER BY total_sold DESC;

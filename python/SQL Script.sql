Create database campus_canteen;
USE campus_canteen;

CREATE TABLE Menu_Items (
    item_id INT AUTO_INCREMENT PRIMARY KEY,
    item_name VARCHAR(100),
    category VARCHAR(50),
    price DECIMAL(10,2),
    available BOOLEAN DEFAULT TRUE
);

INSERT INTO Menu_Items (item_name, category, price)
VALUES
('Chicken Burger', 'Fast Food', 300),
('Pizza', 'Fast Food', 500),
('French Fries', 'Snacks', 200),
('Club Sandwich', 'Fast Food', 350),
('Cold Drink', 'Drinks', 100),
('Tea', 'Drinks', 80);


CREATE TABLE Customers (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_name VARCHAR(100),
    email VARCHAR(100),
    phone VARCHAR(20)
);


CREATE TABLE Orders (
    order_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT,
    item_id INT,
    quantity INT,
    total_price DECIMAL(10,2),
    order_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES Customers(customer_id),
    FOREIGN KEY (item_id) REFERENCES Menu_Items(item_id)
);
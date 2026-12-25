# Campus Canteen Order & Sales Analyzer

## Project Overview
The Campus Canteen Order & Sales Analyzer is a student project developed to manage basic canteen operations and analyze food sales. It combines a responsive website, MySQL database, Python billing system, and sales visualization.

## Features

- Responsive canteen website using HTML, CSS, and Bootstrap.
- Homepage with Hero Banner and Today's Specials.
- Customer Highlights section.
- Full Menu page.
- Customer Feedback Form.
- MySQL database to store menu items, customers, and orders.
- Python billing system with multiple food item selection.
- Automatic bill calculation and itemized receipt.
- SQL sales analysis using SUM() and ORDER BY.
- Matplotlib bar chart for sales visualization.

## Technologies Used

- HTML
- CSS
- Bootstrap
- Python
- MySQL
- MySQL Connector
- Matplotlib
- Git and GitHub

## Project Structure

```text
Campus-Canteen/
│
├── HTML/
│   ├── index.html
│   ├── menu.html
│   └── feedback.html
│
├── database/
│   └── Campus canteen.sql
│
├── python/
│   ├── Billing.py
│   └── sales_analysis.py
│
└── README.md
```

## Database Setup

1. Install MySQL Server and MySQL Workbench.
2. Open the SQL file from the database folder.
3. Execute the SQL script to create the database and tables.
4. Make sure the database name is `campus_canteen`.
5. Configure the MySQL connection details when running the Python programs.

The database contains three main tables:

- `Menu_Items`
- `Customers`
- `Orders`

## Installation

Install the required Python libraries:

```bash
pip install mysql-connector-python matplotlib
```

Make sure Python and MySQL are installed on your computer.

## How to Run

### 1. Run the Website

Open `HTML/index.html` in a web browser.

### 2. Run the Billing System

Open the terminal inside the Python folder and execute:

```bash
python Billing.py
```

### 3. Run Sales Analysis

Execute:

```bash
python sales_analysis.py
```

The program retrieves sales information from MySQL and generates a Matplotlib bar chart.

## Sales Analysis

The project uses SQL aggregation with `SUM()` to calculate total units sold for each food item. The `ORDER BY` clause ranks items from highest to lowest sales. Python and Matplotlib display the results in a bar chart.

## GitHub Repository

Project Source Code:

https://github.com/hassan-szabist/ITC_THEORY_PROJECT

## Conclusion

This project demonstrates the practical use of web development, database management, Python programming, and data visualization to support basic campus canteen operations and sales analysis.

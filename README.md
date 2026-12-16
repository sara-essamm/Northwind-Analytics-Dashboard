# Northwind Analytics Dashboard

An end-to-end sales analytics project built using Python, PostgreSQL, Pandas, Plotly, and Flask.

## Project Overview

This project analyzes the Northwind database and transforms raw sales data into meaningful business insights through an interactive, multi-page web dashboard.

The dashboard retrieves data directly from PostgreSQL, processes it using Python and Pandas, and presents key performance indicators and interactive visualizations using Plotly.

## Dashboard Preview

### Key Performance Indicators (KPIs)
![KPI Dashboard](images/KPI.png)

### Monthly Revenue Trend
![Monthly Revenue Trend](images/Monthly_Revenue_Trend.png)

### Revenue by Category
![Revenue by Category](images/Revenue_by_Category.png)

### Category Revenue Details
![Category Revenue Details](images/Category_Revenue_Details.png)

### Top 10 Customers by Revenue
![Top 10 Customers by Revenue](images/Top_10_Customers_by_Revenue.png)

### Employee Performance
![Employee Performance](images/Employee_Performance.png)

### Employee Performance Details
![Employee Performance Details](images/Employee_Performance_Details.png)

## Technologies Used

- **Python** – Data processing and analysis.
- **PostgreSQL** – Relational database and SQL queries.
- **Pandas** – Data cleaning, transformation, and analysis.
- **Plotly** – Interactive data visualizations.
- **Flask** – Web application and routing.
- **HTML & CSS** – Dashboard structure and styling.
- **Psycopg2** – PostgreSQL database connectivity.

## Dashboard Features

### 1. Key Performance Indicators (KPIs)

- Total Revenue
- Total Orders
- Total Customers
- Total Units Sold
- Average Order Value

### 2. Monthly Revenue Analysis

Visualizes monthly revenue trends to understand sales performance over time.

### 3. Category Performance

Analyzes revenue, total orders, units sold, and revenue contribution across product categories.

### 4. Customer Analysis

Identifies the top 10 customers based on revenue.

### 5. Employee Performance

Evaluates employee performance based on revenue, orders, customers, and units sold.

## Project Structure

```text
Northwind_Analytics_task/
│
├── app.py
├── analysis.py
├── charts.py
├── database.py
├── test_db.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── images/
│   ├── Category_Revenue_Details.png
│   ├── Employee_Performance.png
│   ├── Employee_Performance_Details.png
│   ├── KPI.png
│   ├── Monthly_Revenue_Trend.png
│   ├── Revenue_by_Category.png
│   └── Top_10_Customers_by_Revenue.png
│
├── templates/
│   ├── index.html
│   ├── monthly_revenue.html
│   ├── category_revenue.html
│   ├── customer_revenue.html
│   └── employee_performance.html
│
└── static/
    └── css/
        └── style.css
```

## How to Run the Project

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd Northwind_Analytics_task
```

3. Install the required libraries:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root and configure your PostgreSQL connection:

```ini
DB_HOST=localhost
DB_NAME=northwind
DB_USER=postgres
DB_PASSWORD=your_password
DB_PORT=5432
```

5. Make sure your PostgreSQL server is running and the Northwind database is available.

6. Start the Flask application:

```bash
python app.py
```

7. Open your browser:

```text
http://127.0.0.1:5000/
```

## Data Workflow

PostgreSQL → SQL Data Extraction → Pandas Analysis → KPI Calculations → Plotly Visualizations → Flask Dashboard

## Note

This dashboard fetches the latest available database records whenever a dashboard page is requested or refreshed. It is a refresh-based dynamic dashboard, not a real-time streaming application.

## Author

Sara Essam 
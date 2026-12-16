import pandas as pd
from database import get_connection


def get_analytical_data():

    print("Connecting to database...")

    conn = get_connection()
    cur = conn.cursor()

    try:
        query = """
        SELECT
            o.order_id,
            o.order_date,
            o.required_date,
            o.shipped_date,
            c.customer_id,
            c.company_name AS customer_name,
            e.employee_id,
            e.first_name || ' ' || e.last_name AS employee_name,
            p.product_id,
            p.product_name,
            cat.category_name,
            od.unit_price,
            od.quantity,
            od.discount,
            (od.unit_price * od.quantity * (1 - od.discount))
                AS net_revenue
        FROM orders o
        JOIN order_details od ON o.order_id = od.order_id
        JOIN products p ON od.product_id = p.product_id
        JOIN categories cat ON p.category_id = cat.category_id
        JOIN customers c ON o.customer_id = c.customer_id
        JOIN employees e ON o.employee_id = e.employee_id;
        """

        print("Executing SQL query...")

        cur.execute(query)
        rows = cur.fetchall()

        columns = [description[0] for description in cur.description]

        df = pd.DataFrame(rows, columns=columns)

        print("Query completed!")
        return df

    finally:
        cur.close()
        conn.close()

def calculate_kpis(df):

    total_revenue = df["net_revenue"].sum()

    total_orders = df["order_id"].nunique()

    total_customers = df["customer_id"].nunique()

    total_units_sold = df["quantity"].sum()

    avg_order_value = total_revenue / total_orders

    kpis = {
        "total_revenue": total_revenue,
        "total_orders": total_orders,
        "total_customers": total_customers,
        "total_units_sold": total_units_sold,
        "avg_order_value": avg_order_value
    }

    return kpis

def customer_analysis(df):

    customer_summary = (
        df.groupby(["customer_id", "customer_name"])
        .agg(
            total_orders=("order_id", "nunique"),
            total_units=("quantity", "sum"),
            total_revenue=("net_revenue", "sum")
        )
        .reset_index()
    )

    # Calculate revenue contribution
    total_revenue = customer_summary["total_revenue"].sum()

    customer_summary["revenue_share"] = (
        customer_summary["total_revenue"] / total_revenue * 100
    )

    # Sort by revenue and select top 10
    top_customers = customer_summary.sort_values(
        by="total_revenue",
        ascending=False
    ).head(10)

    return top_customers


def category_analysis(df):

    category_summary = (
        df.groupby("category_name")
        .agg(
            total_orders=("order_id", "nunique"),
            total_units=("quantity", "sum"),
            total_revenue=("net_revenue", "sum")
        )
        .reset_index()
    )

    # Calculate revenue contribution
    total_revenue = category_summary["total_revenue"].sum()

    category_summary["revenue_share"] = (
        category_summary["total_revenue"] / total_revenue * 100
    )

    # Sort categories by revenue
    category_summary = category_summary.sort_values(
        by="total_revenue",
        ascending=False
    )

    return category_summary


def employee_analysis(df):

    employee_summary = (
        df.groupby(["employee_id", "employee_name"])
        .agg(
            total_orders=("order_id", "nunique"),
            total_customers=("customer_id", "nunique"),
            total_units=("quantity", "sum"),
            total_revenue=("net_revenue", "sum")
        )
        .reset_index()
    )

    # Sort employees by revenue
    employee_summary = employee_summary.sort_values(
        by="total_revenue",
        ascending=False
    )

    return employee_summary


def monthly_revenue_analysis(df):

    # Make sure order_date is datetime
    df["order_date"] = pd.to_datetime(df["order_date"])

    # Extract year and month
    df["year_month"] = df["order_date"].dt.to_period("M")

    # Group revenue by month
    monthly_summary = (
        df.groupby("year_month")
        .agg(
            total_revenue=("net_revenue", "sum"),
            total_orders=("order_id", "nunique")
        )
        .reset_index()
    )

    # Convert Period to string for charts
    monthly_summary["year_month"] = (
        monthly_summary["year_month"].astype(str)
    )

    return monthly_summary


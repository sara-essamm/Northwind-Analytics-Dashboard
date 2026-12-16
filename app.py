from flask import Flask, render_template


from analysis import (
    get_analytical_data,
    calculate_kpis,
    monthly_revenue_analysis,
    category_analysis,
    customer_analysis,
    employee_analysis
)

from charts import create_monthly_revenue_chart, create_category_revenue_chart, create_customer_revenue_chart,create_employee_revenue_chart

app = Flask(__name__)

@app.route("/")
def home():

    # Get data from PostgreSQL
    df = get_analytical_data()

    # Calculate KPIs
    kpis = calculate_kpis(df)

    # Monthly analysis
    monthly_summary = monthly_revenue_analysis(df)

    # Create Plotly chart
    monthly_fig = create_monthly_revenue_chart(monthly_summary)

    # Convert chart into HTML
    monthly_chart = monthly_fig.to_html(
        full_html=False,
        include_plotlyjs="cdn"
    )
    # Category analysis
    category_summary = category_analysis(df)
    
    category_records = category_summary.to_dict(orient="records")
    
    category_fig = create_category_revenue_chart(category_summary)

    category_chart = category_fig.to_html(
    full_html=False,
    include_plotlyjs=False
)

    # Customer analysis
    customer_summary = customer_analysis(df)

    customer_fig = create_customer_revenue_chart(customer_summary)

    customer_chart = customer_fig.to_html(
    full_html=False,
    include_plotlyjs=False
)
    employee_summary = employee_analysis(df)

    employee_fig = create_employee_revenue_chart(employee_summary)

    employee_chart = employee_fig.to_html(
    full_html=False,
    include_plotlyjs=False
)

    return render_template(
        "index.html",
        kpis=kpis,
        monthly_chart=monthly_chart,
        category_chart=category_chart,
        customer_chart=customer_chart,
        employee_chart =employee_chart,
        category_records=category_records
    )
    
@app.route("/monthly-revenue")
def monthly_revenue_page():

    df = get_analytical_data()

    monthly_summary = monthly_revenue_analysis(df)

    monthly_fig = create_monthly_revenue_chart(monthly_summary)

    monthly_chart = monthly_fig.to_html(
        full_html=False,
        include_plotlyjs="cdn"
    )

    return render_template(
        "monthly_revenue.html",
        monthly_chart=monthly_chart
    )
@app.route("/category-revenue")
def category_revenue_page():

    df = get_analytical_data()

    category_summary = category_analysis(df)
    
    category_records = category_summary.to_dict(orient="records")

    category_fig = create_category_revenue_chart(category_summary)

    category_chart = category_fig.to_html(
        full_html=False,
        include_plotlyjs="cdn"
    )

    return render_template(
        "category_revenue.html",
        category_chart=category_chart,
        category_records=category_records
    )
@app.route("/customer-revenue")
def customer_revenue_page():

    df = get_analytical_data()

    customer_summary = customer_analysis(df)

    customer_fig = create_customer_revenue_chart(customer_summary)

    customer_chart = customer_fig.to_html(
        full_html=False,
        include_plotlyjs="cdn"
    )

    return render_template(
        "customer_revenue.html",
        customer_chart=customer_chart
    )
@app.route("/employee-performance")
def employee_performance_page():

    df = get_analytical_data()

    employee_summary = employee_analysis(df)
    employee_records = employee_summary.to_dict(orient="records")

    employee_fig = create_employee_revenue_chart(employee_summary)

    employee_chart = employee_fig.to_html(
        full_html=False,
        include_plotlyjs="cdn"
    )

    return render_template(
    "employee_performance.html",
    employee_chart=employee_chart,
    employee_records=employee_records
)


if __name__ == "__main__":
    app.run(debug=True)

import plotly.express as px


def create_monthly_revenue_chart(monthly_summary):

    fig = px.line(
        monthly_summary,
        x="year_month",
        y="total_revenue",
        title="Monthly Revenue Trend",
        markers=True,
        labels={
            "year_month": "Month",
            "total_revenue": "Revenue"
        }
    )

    fig.update_layout(
        template="plotly_white",
        xaxis_title="Month",
        yaxis_title="Revenue",
        hovermode="x unified"
    )

    return fig
def create_category_revenue_chart(category_summary):
    fig = px.bar(
        category_summary,
        x="category_name",
        y="total_revenue",
        title="Revenue by Category",
        text_auto=".2s",
        labels={
            "category_name": "Category",
            "total_revenue": "Revenue"
        }
    )

    fig.update_layout(
        template="plotly_white",
        xaxis_title="Category",
        yaxis_title="Revenue"
    )

    return fig

def create_customer_revenue_chart(customer_summary):
    fig = px.bar(
        customer_summary,
        x="total_revenue",
        y="customer_name",
        orientation="h",
        title="Top 10 Customers by Revenue",
        text_auto=".2s",
        labels={
            "customer_name": "Customer",
            "total_revenue": "Revenue"
        }
    )

    fig.update_layout(
        template="plotly_white",
        yaxis={"categoryorder": "total ascending"},
        xaxis_title="Revenue",
        yaxis_title="Customer"
    )

    return fig
def create_employee_revenue_chart(employee_summary):

    fig = px.bar(
        employee_summary,
        x="total_revenue",
        y="employee_name",
        orientation="h",
        title="Revenue by Employee",
        text_auto=".2s",
        labels={
            "employee_name": "Employee",
            "total_revenue": "Revenue"
        }
    )

    fig.update_layout(
        template="plotly_white",
        yaxis={"categoryorder": "total ascending"},
        xaxis_title="Revenue",
        yaxis_title="Employee"
    )

    return fig

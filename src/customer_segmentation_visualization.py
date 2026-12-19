
import plotly.express as px


# -----------------------------------------------
# 1. CUSTOMER DISTRIBUTION
# -----------------------------------------------

def create_segment_distribution_chart(segmented_customers):

    segment_counts = (
        segmented_customers["Segment"]
        .value_counts()
        .reset_index()
    )

    segment_counts.columns = [
        "Segment",
        "Customer_Count"
    ]

    fig = px.pie(
        segment_counts,
        names="Segment",
        values="Customer_Count",
        title="Customer Distribution by Segment",
        hole=0.4
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    fig.update_layout(
        template="plotly_white"
    )

    return fig


# -----------------------------------------------
# 2. AVERAGE MONTHLY CHARGES
# -----------------------------------------------

def create_segment_charges_chart(cluster_summary):

    fig = px.bar(
        cluster_summary,
        x="Segment",
        y="Average_Monthly_Charges",
        color="Segment",
        title="Average Monthly Charges by Segment",
        text_auto=".2f",
        labels={
            "Average_Monthly_Charges": "Average Monthly Charges",
            "Segment": "Customer Segment"
        }
    )

    fig.update_layout(
        template="plotly_white",
        showlegend=False
    )

    return fig


# -----------------------------------------------
# 3. CUSTOMER SEGMENT SCATTER PLOT
# -----------------------------------------------

def create_segment_scatter_chart(segmented_customers):

    fig = px.scatter(
        segmented_customers,
        x="Tenure",
        y="MonthlyCharges",
        color="Segment",
        hover_data=[
            "Customer_ID",
            "TotalCharges"
        ],
        title="Customer Segmentation: Tenure vs Monthly Charges",
        labels={
            "Tenure": "Tenure (Months)",
            "MonthlyCharges": "Monthly Charges"
        },
        opacity=0.65
    )

    fig.update_layout(
        template="plotly_white"
    )

    return fig

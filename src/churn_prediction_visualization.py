
import plotly.express as px
import plotly.graph_objects as go


def create_risk_distribution_chart(scored_customers):

    risk_order = ["High Risk", "Medium Risk", "Low Risk"]

    risk_counts = (
        scored_customers["Risk_Category"]
        .value_counts()
        .reindex(risk_order, fill_value=0)
        .reset_index()
    )

    risk_counts.columns = ["Risk Category", "Customers"]

    fig = px.bar(
        risk_counts,
        x="Risk Category",
        y="Customers",
        color="Risk Category",
        text="Customers",
        category_orders={
            "Risk Category": risk_order
        },
        title="Customer Churn Risk Distribution"
    )

    fig.update_traces(
        textposition="outside"
    )

    fig.update_layout(
        xaxis_title="Risk Category",
        yaxis_title="Number of Customers",
        showlegend=False
    )

    return fig


def create_confusion_matrix_chart(metrics):

    matrix = metrics["confusion_matrix"]

    fig = go.Figure(
        data=go.Heatmap(
            z=matrix,
            x=["Predicted No Churn", "Predicted Churn"],
            y=["Actual No Churn", "Actual Churn"],
            text=matrix,
            texttemplate="%{text}",
            colorscale="Blues",
            showscale=True
        )
    )

    fig.update_layout(
        title="Churn Prediction Confusion Matrix",
        xaxis_title="Predicted Class",
        yaxis_title="Actual Class"
    )

    return fig

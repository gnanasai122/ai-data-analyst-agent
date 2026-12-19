
import plotly.express as px


def create_churn_contract_chart(churn_summary):

    fig = px.bar(
        churn_summary,
        x="Contract",
        y="Churn_Rate",
        color="Contract",
        text="Churn_Rate",
        title="Customer Churn Rate by Contract Type",
        labels={
            "Contract": "Contract Type",
            "Churn_Rate": "Churn Rate (%)"
        }
    )

    fig.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside"
    )

    fig.update_layout(
        yaxis_title="Churn Rate (%)",
        xaxis_title="Contract Type",
        yaxis_range=[0, 50],
        showlegend=False
    )

    return fig

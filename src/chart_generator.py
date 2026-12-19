
import plotly.express as px


def generate_chart(df, plan, result):
    """
    Automatically generate a Plotly chart based on
    the analysis plan and calculated result.
    """

    action = plan.get("action")
    column = plan.get("column")
    group_by = plan.get("group_by")

    # --------------------------------------------
    # 1. Grouped analysis -> Bar chart
    # --------------------------------------------

    if action == "group_aggregate":

        chart_df = df.groupby(
            group_by,
            dropna=False
        )[column].agg(
            plan["aggregation"]
        ).reset_index()

        fig = px.bar(
            chart_df,
            x=group_by,
            y=column,
            title=f"{plan['aggregation'].title()} {column} by {group_by}",
            text_auto=".2f"
        )

        return fig

    # --------------------------------------------
    # 2. Value counts -> Bar or pie chart
    # --------------------------------------------

    elif action == "value_counts":

        chart_df = (
            df[column]
            .fillna("Missing")
            .astype(str)
            .value_counts()
            .reset_index()
        )

        chart_df.columns = [column, "Count"]

        if len(chart_df) <= 6:

            fig = px.pie(
                chart_df,
                names=column,
                values="Count",
                title=f"Distribution of {column}",
                hole=0.4
            )

        else:

            fig = px.bar(
                chart_df,
                x=column,
                y="Count",
                title=f"Distribution of {column}",
                text_auto=True
            )

        return fig

    # --------------------------------------------
    # 3. Correlation -> Heatmap
    # --------------------------------------------

    elif action == "correlation":

        correlation_df = (
            df.select_dtypes(include="number")
            .corr()
        )

        fig = px.imshow(
            correlation_df,
            text_auto=".2f",
            color_continuous_scale="RdBu_r",
            title="Numerical Feature Correlation"
        )

        return fig

    # --------------------------------------------
    # 4. Numerical analysis -> Histogram
    # --------------------------------------------

    elif action in ["mean", "median", "sum", "min", "max"]:

        fig = px.histogram(
            df,
            x=column,
            title=f"Distribution of {column}",
            marginal="box"
        )

        return fig

    # --------------------------------------------
    # 5. Unsupported chart
    # --------------------------------------------

    return None

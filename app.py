
import streamlit as st
import pandas as pd
import plotly.express as px

from src.data_loader import load_dataset
from src.data_profiler import (
    profile_dataset,
    get_missing_values,
    get_statistical_summary
)
from src.question_answering import analyze_question
from src.chart_generator import generate_chart
from src.business_insights import generate_business_insights

# Customer churn analysis
from src.churn_analysis import calculate_churn_by_contract
from src.churn_visualization import create_churn_contract_chart

# Customer churn prediction
from src.churn_prediction import train_churn_model
from src.churn_prediction_visualization import (
    create_risk_distribution_chart,
    create_confusion_matrix_chart
)

# Customer segmentation
from src.customer_segmentation import train_customer_segmentation
from src.customer_segmentation_visualization import (
    create_segment_distribution_chart,
    create_segment_charges_chart,
    create_segment_scatter_chart
)

# Advanced customer intelligence - Phase 8
from src.advanced_analysis import compare_customer_segments
from src.recommendation_engine import (
    generate_customer_recommendations
)


# ------------------------------------------------
# PAGE CONFIGURATION
# ------------------------------------------------

st.set_page_config(
    page_title="AI Data Analyst Agent",
    page_icon="📊",
    layout="wide"
)


# ------------------------------------------------
# CACHED MACHINE LEARNING FUNCTIONS
# ------------------------------------------------

@st.cache_data(show_spinner=False)
def get_churn_prediction_results(data):
    return train_churn_model(data)


@st.cache_data(show_spinner=False)
def get_customer_segmentation_results(data):
    return train_customer_segmentation(
        data,
        n_clusters=4
    )


@st.cache_data(show_spinner=False)
def get_advanced_comparison_results(
    segmented_customers,
    all_customers_scored
):
    return compare_customer_segments(
        segmented_customers,
        all_customers_scored
    )


# ------------------------------------------------
# APPLICATION HEADER
# ------------------------------------------------

st.title("🤖 AI Data Analyst Agent")

st.caption(
    "Upload your dataset, explore its structure, "
    "ask questions, and generate AI-powered business insights."
)


# ------------------------------------------------
# DATASET UPLOAD
# ------------------------------------------------

st.sidebar.header("Dataset Upload")

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV or Excel",
    type=["csv", "xlsx", "xls"]
)


if uploaded_file is not None:

    try:

        # ------------------------------------------------
        # LOAD DATASET
        # ------------------------------------------------

        df = load_dataset(uploaded_file)

        profile = profile_dataset(df)

        st.success(
            f"Successfully loaded: {uploaded_file.name}"
        )

        # These variables allow later sections to reuse
        # the results without training the models again.
        prediction_result = None
        segmentation_result = None

        # ------------------------------------------------
        # DATASET OVERVIEW
        # ------------------------------------------------

        st.subheader("📊 Dataset Overview")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Total Rows",
            f"{profile['rows']:,}"
        )

        c2.metric(
            "Total Columns",
            profile["columns"]
        )

        c3.metric(
            "Missing Values",
            profile["missing_values"]
        )

        c4.metric(
            "Duplicate Rows",
            profile["duplicate_rows"]
        )

        st.divider()

        # ------------------------------------------------
        # DATASET PREVIEW
        # ------------------------------------------------

        st.subheader("Dataset Preview")

        st.dataframe(
            df.head(10),
            width="stretch"
        )

        # ------------------------------------------------
        # COLUMN INFORMATION
        # ------------------------------------------------

        st.subheader("Column Information")

        column_info = pd.DataFrame({
            "Column": df.columns,
            "Data Type": df.dtypes.astype(str).values,
            "Non-Null Count": df.notnull().sum().values,
            "Missing Count": df.isnull().sum().values
        })

        st.dataframe(
            column_info,
            width="stretch"
        )

        st.divider()

        # ------------------------------------------------
        # MISSING VALUE ANALYSIS
        # ------------------------------------------------

        st.subheader("Missing Value Analysis")

        missing_df = get_missing_values(df)

        st.dataframe(
            missing_df,
            width="stretch"
        )

        missing_chart = missing_df[
            missing_df["Missing Values"] > 0
        ]

        if not missing_chart.empty:

            fig = px.bar(
                missing_chart,
                x="Column",
                y="Missing Values",
                title="Missing Values by Column"
            )

            st.plotly_chart(
                fig,
                width="stretch"
            )

        else:

            st.success("No missing values found.")

        st.divider()

        # ------------------------------------------------
        # STATISTICAL SUMMARY
        # ------------------------------------------------

        st.subheader("Statistical Summary")

        summary = get_statistical_summary(df)

        st.dataframe(
            summary,
            width="stretch"
        )

        st.divider()

        # ------------------------------------------------
        # COLUMN CATEGORIES
        # ------------------------------------------------

        st.subheader("Column Categories")

        left, right = st.columns(2)

        with left:

            st.markdown("**Numerical Columns**")

            st.write(
                profile["numerical_columns"]
            )

        with right:

            st.markdown("**Categorical Columns**")

            st.write(
                profile["categorical_columns"]
            )

        st.divider()

        # ------------------------------------------------
        # CUSTOMER CHURN ANALYSIS
        # ------------------------------------------------

        st.header("📉 Customer Churn Analysis")

        st.write(
            "Analyze customer churn patterns across different "
            "contract types to identify customer retention risks."
        )

        if (
            "Contract" in df.columns
            and "Churn" in df.columns
        ):

            try:

                churn_summary = calculate_churn_by_contract(df)

                if not churn_summary.empty:

                    total_customers = int(
                        churn_summary["Total_Customers"].sum()
                    )

                    total_churned = int(
                        churn_summary["Churned_Customers"].sum()
                    )

                    overall_churn_rate = (
                        total_churned / total_customers * 100
                        if total_customers > 0
                        else 0
                    )

                    highest_churn = churn_summary.iloc[0]

                    c1, c2, c3 = st.columns(3)

                    c1.metric(
                        "Total Customers",
                        f"{total_customers:,}"
                    )

                    c2.metric(
                        "Churned Customers",
                        f"{total_churned:,}"
                    )

                    c3.metric(
                        "Overall Churn Rate",
                        f"{overall_churn_rate:.2f}%"
                    )

                    st.divider()

                    st.subheader(
                        "Churn Rate by Contract Type"
                    )

                    st.dataframe(
                        churn_summary,
                        width="stretch",
                        hide_index=True
                    )

                    st.subheader(
                        "📊 Contract-wise Churn Visualization"
                    )

                    churn_fig = create_churn_contract_chart(
                        churn_summary
                    )

                    st.plotly_chart(
                        churn_fig,
                        width="stretch"
                    )

                    st.subheader("🔍 Key Finding")

                    st.warning(
                        f"{highest_churn['Contract']} customers have "
                        f"the highest churn rate of "
                        f"{highest_churn['Churn_Rate']:.2f}%."
                    )

                    st.info(
                        "Longer-term contracts show lower churn rates "
                        "in this dataset. This is an observed association, "
                        "not proof that contract duration causes retention."
                    )

                else:

                    st.info(
                        "No valid contract and churn records are available."
                    )

            except Exception as churn_error:

                st.error(
                    f"Churn analysis failed: {churn_error}"
                )

        else:

            st.info(
                "Upload a dataset containing both 'Contract' "
                "and 'Churn' columns to use this feature."
            )

        st.divider()

        # ------------------------------------------------
        # HIGH-RISK CUSTOMER IDENTIFICATION
        # ------------------------------------------------

        st.header("🎯 High-Risk Customer Identification")

        st.write(
            "Use machine learning to estimate customer churn "
            "probabilities and identify customers who may need "
            "retention attention."
        )

        if "Churn" in df.columns:

            try:

                with st.spinner(
                    "Training machine learning models and identifying customer risks..."
                ):

                    prediction_result = get_churn_prediction_results(df)

                metrics = prediction_result["metrics"]

                scored_customers = prediction_result[
                    "scored_customers"
                ]

                all_customers_scored = prediction_result[
                    "all_customers_scored"
                ]

                # ------------------------------------
                # MODEL PERFORMANCE
                # ------------------------------------

                st.subheader("🤖 Model Performance")

                m1, m2, m3 = st.columns(3)

                m1.metric(
                    "Accuracy",
                    f"{metrics['accuracy'] * 100:.2f}%"
                )

                m2.metric(
                    "Precision",
                    f"{metrics['precision'] * 100:.2f}%"
                )

                m3.metric(
                    "Recall",
                    f"{metrics['recall'] * 100:.2f}%"
                )

                m4, m5 = st.columns(2)

                m4.metric(
                    "F1 Score",
                    f"{metrics['f1_score'] * 100:.2f}%"
                )

                m5.metric(
                    "ROC-AUC",
                    f"{metrics['roc_auc']:.4f}"
                )

                st.caption(
                    "Performance metrics are calculated on a held-out "
                    "20% test set. They are not training-set scores."
                )

                st.divider()

                # ------------------------------------
                # FULL DATASET RISK DISTRIBUTION
                # ------------------------------------

                st.subheader(
                    "📊 Full-Dataset Customer Risk Distribution"
                )

                risk_counts = (
                    all_customers_scored["Risk_Category"]
                    .value_counts()
                )

                total_scored_customers = len(
                    all_customers_scored
                )

                high_count = risk_counts.get("High Risk", 0)
                medium_count = risk_counts.get("Medium Risk", 0)
                low_count = risk_counts.get("Low Risk", 0)

                r1, r2, r3, r4 = st.columns(4)

                r1.metric(
                    "Total Customers Scored",
                    f"{total_scored_customers:,}"
                )

                r2.metric(
                    "High-Risk Customers",
                    f"{high_count:,}"
                )

                r3.metric(
                    "Medium-Risk Customers",
                    f"{medium_count:,}"
                )

                r4.metric(
                    "Low-Risk Customers",
                    f"{low_count:,}"
                )

                risk_fig = create_risk_distribution_chart(
                    all_customers_scored
                )

                st.plotly_chart(
                    risk_fig,
                    width="stretch"
                )

                st.caption(
                    "These predictions cover all eligible customers "
                    "in the uploaded dataset. Risk thresholds: "
                    "High ≥ 70%, Medium ≥ 40%, Low < 40%."
                )

                st.info(
                    "Full-dataset risk scores are generated by a model "
                    "trained on all available labeled records. They are "
                    "useful for customer prioritization, not independent "
                    "model-performance evaluation."
                )

                st.divider()

                # ------------------------------------
                # CONFUSION MATRIX
                # ------------------------------------

                st.subheader(
                    "📈 Model Confusion Matrix"
                )

                matrix_fig = create_confusion_matrix_chart(
                    metrics
                )

                st.plotly_chart(
                    matrix_fig,
                    width="stretch"
                )

                st.caption(
                    "The confusion matrix compares actual churn labels "
                    "with predictions on the held-out test set."
                )

                st.divider()

                # ------------------------------------
                # TOP 10 HIGH-RISK CUSTOMERS
                # ------------------------------------

                st.subheader(
                    "🚨 Top 10 Highest-Risk Customers"
                )

                high_risk_customers = all_customers_scored[
                    all_customers_scored["Risk_Category"] == "High Risk"
                ].copy()

                display_columns = [
                    "Customer_ID",
                    "Churn_Risk_Score",
                    "Risk_Category"
                ]

                if not high_risk_customers.empty:

                    st.dataframe(
                        high_risk_customers[
                            display_columns
                        ].head(10),
                        width="stretch",
                        hide_index=True
                    )

                else:

                    st.info(
                        "No customers currently meet the high-risk threshold."
                    )

                st.divider()

                # ------------------------------------
                # SEARCHABLE RISK TABLE
                # ------------------------------------

                st.subheader(
                    "🔎 Search All Customer Risk Predictions"
                )

                st.write(
                    "Search customers by Customer ID and filter "
                    "the results by their risk category."
                )

                search_col, filter_col = st.columns(2)

                with search_col:

                    customer_search = st.text_input(
                        "Search Customer ID",
                        placeholder="Enter customer ID..."
                    )

                with filter_col:

                    risk_filter = st.selectbox(
                        "Filter by Risk Category",
                        [
                            "All Risk Categories",
                            "High Risk",
                            "Medium Risk",
                            "Low Risk"
                        ]
                    )

                filtered_customers = all_customers_scored.copy()

                if customer_search.strip():

                    filtered_customers = filtered_customers[
                        filtered_customers["Customer_ID"]
                        .astype(str)
                        .str.contains(
                            customer_search.strip(),
                            case=False,
                            na=False
                        )
                    ]

                if risk_filter != "All Risk Categories":

                    filtered_customers = filtered_customers[
                        filtered_customers["Risk_Category"] == risk_filter
                    ]

                st.caption(
                    f"Showing {len(filtered_customers):,} "
                    f"of {total_scored_customers:,} customers."
                )

                st.dataframe(
                    filtered_customers,
                    width="stretch",
                    hide_index=True
                )

                st.divider()

                # ------------------------------------
                # DOWNLOAD FULL RISK REPORT
                # ------------------------------------

                st.subheader(
                    "📥 Download Full Customer Risk Report"
                )

                download_df = all_customers_scored[
                    display_columns
                ].copy()

                csv_data = download_df.to_csv(
                    index=False
                ).encode("utf-8")

                st.download_button(
                    label="Download All Customer Predictions (CSV)",
                    data=csv_data,
                    file_name="full_customer_risk_report.csv",
                    mime="text/csv"
                )

                st.caption(
                    f"The report includes {len(download_df):,} "
                    "customers and their predicted churn risk scores. "
                    "Actual churn labels are excluded from this report."
                )

                st.info(
                    "Risk scores are model estimates, not guarantees "
                    "that a customer will churn. The 40% and 70% "
                    "classification thresholds are initial illustrative "
                    "thresholds and have not been validated as business "
                    "decision thresholds."
                )

            except Exception as prediction_error:

                st.error(
                    f"Customer churn prediction failed: {prediction_error}"
                )

        else:

            st.info(
                "Upload a dataset containing a 'Churn' column "
                "to use customer risk prediction."
            )

        st.divider()

        # ------------------------------------------------
        # CUSTOMER SEGMENTATION - PHASE 7
        # ------------------------------------------------

        st.header("👥 Customer Segmentation")

        st.write(
            "Use K-Means clustering to group customers according "
            "to their tenure and spending behavior."
        )

        required_segmentation_columns = [
            "tenure",
            "MonthlyCharges",
            "TotalCharges"
        ]

        if all(
            column in df.columns
            for column in required_segmentation_columns
        ):

            try:

                with st.spinner(
                    "Analyzing customer segments using K-Means..."
                ):

                    segmentation_result = (
                        get_customer_segmentation_results(df)
                    )

                segmented_customers = segmentation_result[
                    "segmented_customers"
                ]

                cluster_summary = segmentation_result[
                    "cluster_summary"
                ]

                silhouette = segmentation_result[
                    "silhouette_score"
                ]

                # ------------------------------------
                # SEGMENTATION METRICS
                # ------------------------------------

                st.subheader("📊 Segmentation Overview")

                s1, s2, s3 = st.columns(3)

                s1.metric(
                    "Total Customers Segmented",
                    f"{len(segmented_customers):,}"
                )

                s2.metric(
                    "Number of Segments",
                    segmentation_result["n_clusters"]
                )

                s3.metric(
                    "Silhouette Score",
                    f"{silhouette:.3f}"
                )

                st.caption(
                    "The silhouette score measures cluster separation. "
                    "Higher values generally indicate better-separated groups."
                )

                st.divider()

                # ------------------------------------
                # CLUSTER SUMMARY
                # ------------------------------------

                st.subheader(
                    "📋 Customer Segment Summary"
                )

                st.dataframe(
                    cluster_summary.round(2),
                    width="stretch",
                    hide_index=True
                )

                st.divider()

                # ------------------------------------
                # CUSTOMER DISTRIBUTION
                # ------------------------------------

                st.subheader(
                    "📈 Customer Distribution by Segment"
                )

                distribution_chart = (
                    create_segment_distribution_chart(
                        segmented_customers
                    )
                )

                st.plotly_chart(
                    distribution_chart,
                    width="stretch"
                )

                st.divider()

                # ------------------------------------
                # AVERAGE MONTHLY CHARGES
                # ------------------------------------

                st.subheader(
                    "💰 Average Monthly Charges by Segment"
                )

                charges_chart = create_segment_charges_chart(
                    cluster_summary
                )

                st.plotly_chart(
                    charges_chart,
                    width="stretch"
                )

                st.divider()

                # ------------------------------------
                # CUSTOMER BEHAVIOR SCATTER PLOT
                # ------------------------------------

                st.subheader(
                    "🔍 Customer Behavior Analysis"
                )

                scatter_chart = create_segment_scatter_chart(
                    segmented_customers
                )

                st.plotly_chart(
                    scatter_chart,
                    width="stretch"
                )

                st.divider()

                # ------------------------------------
                # BUSINESS INTERPRETATION
                # ------------------------------------

                st.subheader(
                    "💡 Customer Segment Interpretation"
                )

                for _, segment in cluster_summary.iterrows():

                    with st.expander(
                        f"{segment['Segment']} "
                        f"({int(segment['Customer_Count']):,} customers)"
                    ):

                        st.write(
                            f"**Average tenure:** "
                            f"{segment['Average_Tenure']:.2f} months"
                        )

                        st.write(
                            f"**Average monthly charges:** "
                            f"${segment['Average_Monthly_Charges']:.2f}"
                        )

                        st.write(
                            f"**Average total charges:** "
                            f"${segment['Average_Total_Charges']:.2f}"
                        )

                        if segment["Average_Tenure"] >= 36:

                            st.write(
                                "This group has relatively established customers."
                            )

                        else:

                            st.write(
                                "This group has relatively newer customers."
                            )

                        if segment["Average_Monthly_Charges"] >= 70:

                            st.write(
                                "This group has relatively higher monthly spending."
                            )

                        else:

                            st.write(
                                "This group has relatively lower monthly spending."
                            )

                st.divider()

                # ------------------------------------
                # FILTER CUSTOMER SEGMENTS
                # ------------------------------------

                st.subheader(
                    "🔎 Explore Individual Customer Segments"
                )

                selected_segment = st.selectbox(
                    "Select Customer Segment",
                    [
                        "All Segments"
                    ] + sorted(
                        segmented_customers["Segment"].unique()
                    )
                )

                filtered_segments = segmented_customers.copy()

                if selected_segment != "All Segments":

                    filtered_segments = filtered_segments[
                        filtered_segments["Segment"] == selected_segment
                    ]

                st.caption(
                    f"Showing {len(filtered_segments):,} customers."
                )

                st.dataframe(
                    filtered_segments,
                    width="stretch",
                    hide_index=True
                )

                st.divider()

                # ------------------------------------
                # DOWNLOAD SEGMENTATION REPORT
                # ------------------------------------

                st.subheader(
                    "📥 Download Customer Segmentation Report"
                )

                segmentation_csv = segmented_customers.to_csv(
                    index=False
                ).encode("utf-8")

                st.download_button(
                    label="Download Customer Segmentation Report (CSV)",
                    data=segmentation_csv,
                    file_name="customer_segmentation_report.csv",
                    mime="text/csv"
                )

                st.info(
                    "Segment numbers are cluster identifiers, not rankings. "
                    "Interpret customer groups using their average tenure "
                    "and spending characteristics. The four-cluster model "
                    "was selected for business interpretability after "
                    "comparing cluster counts from 2 to 8."
                )

            except Exception as segmentation_error:

                st.error(
                    f"Customer segmentation failed: {segmentation_error}"
                )

        else:

            st.info(
                "Customer segmentation requires these columns: "
                "tenure, MonthlyCharges and TotalCharges."
            )

        st.divider()

        # ------------------------------------------------
        # PHASE 8 - ADVANCED CUSTOMER INTELLIGENCE
        # ------------------------------------------------

        st.header("🧠 Advanced Customer Intelligence")

        st.write(
            "Combine customer segmentation and machine learning "
            "churn predictions to identify important customer groups "
            "and generate AI-powered retention recommendations."
        )

        advanced_columns_available = (
            "Churn" in df.columns
            and all(
                column in df.columns
                for column in required_segmentation_columns
            )
        )

        if advanced_columns_available:

            if (
                prediction_result is not None
                and segmentation_result is not None
            ):

                try:

                    with st.spinner(
                        "Combining customer segmentation and churn-risk results..."
                    ):

                        advanced_results = (
                            get_advanced_comparison_results(
                                segmentation_result[
                                    "segmented_customers"
                                ],
                                prediction_result[
                                    "all_customers_scored"
                                ]
                            )
                        )

                    combined_customers = advanced_results[
                        "combined_customers"
                    ]

                    comparison = advanced_results[
                        "segment_comparison"
                    ]

                    matched_count = advanced_results[
                        "matched_customer_count"
                    ]

                    total_high_risk = advanced_results[
                        "total_high_risk_customers"
                    ]

                    # --------------------------------
                    # OVERALL ADVANCED METRICS
                    # --------------------------------

                    st.subheader(
                        "📊 Advanced Customer Analysis Overview"
                    )

                    total_segments = len(comparison)

                    highest_risk_segment = comparison.loc[
                        comparison["Average_Churn_Risk"].idxmax()
                    ]

                    highest_revenue_segment = comparison.loc[
                        comparison["Total_Monthly_Charges"].idxmax()
                    ]

                    a1, a2, a3, a4 = st.columns(4)

                    a1.metric(
                        "Matched Customers",
                        f"{matched_count:,}"
                    )

                    a2.metric(
                        "Customer Segments",
                        total_segments
                    )

                    a3.metric(
                        "High-Risk Customers",
                        f"{total_high_risk:,}"
                    )

                    a4.metric(
                        "Priority Segment",
                        highest_risk_segment["Segment"]
                    )

                    st.caption(
                        "All metrics below are calculated using the "
                        "matched customer records from both models."
                    )

                    st.divider()

                    # --------------------------------
                    # COMPARATIVE SEGMENT TABLE
                    # --------------------------------

                    st.subheader(
                        "📋 Customer Segment Comparison"
                    )

                    st.dataframe(
                        comparison,
                        width="stretch",
                        hide_index=True
                    )

                    st.divider()

                    # --------------------------------
                    # HIGH-RISK DISTRIBUTION
                    # --------------------------------

                    st.subheader(
                        "🚨 High-Risk Customers by Segment"
                    )

                    risk_chart = px.bar(
                        comparison,
                        x="Segment",
                        y="High_Risk_Customers",
                        color="Segment",
                        text="High_Risk_Customers",
                        title="High-Risk Customer Count by Segment",
                        labels={
                            "High_Risk_Customers": "High-Risk Customers",
                            "Segment": "Customer Segment"
                        }
                    )

                    risk_chart.update_layout(
                        showlegend=False
                    )

                    st.plotly_chart(
                        risk_chart,
                        width="stretch"
                    )

                    st.caption(
                        f"The segment-level high-risk customer counts "
                        f"sum to {total_high_risk:,}."
                    )

                    st.divider()

                    # --------------------------------
                    # AVERAGE PREDICTED CHURN RISK
                    # --------------------------------

                    st.subheader(
                        "📈 Average Predicted Churn Risk by Segment"
                    )

                    churn_risk_chart = px.bar(
                        comparison,
                        x="Segment",
                        y="Average_Churn_Risk",
                        color="Segment",
                        text="Average_Churn_Risk",
                        title="Average Predicted Churn-Risk Score",
                        labels={
                            "Average_Churn_Risk": "Average Risk Score",
                            "Segment": "Customer Segment"
                        }
                    )

                    churn_risk_chart.update_layout(
                        showlegend=False
                    )

                    st.plotly_chart(
                        churn_risk_chart,
                        width="stretch"
                    )

                    st.caption(
                        "These are average model-predicted risk scores, "
                        "not actual churn percentages."
                    )

                    st.divider()

                    # --------------------------------
                    # MONTHLY CHARGE COMPARISON
                    # --------------------------------

                    st.subheader(
                        "💰 Monthly Charges by Segment"
                    )

                    revenue_chart = px.bar(
                        comparison,
                        x="Segment",
                        y="Total_Monthly_Charges",
                        color="Segment",
                        text="Total_Monthly_Charges",
                        title="Total Monthly Charges by Customer Segment",
                        labels={
                            "Total_Monthly_Charges": "Total Monthly Charges",
                            "Segment": "Customer Segment"
                        }
                    )

                    revenue_chart.update_layout(
                        showlegend=False
                    )

                    st.plotly_chart(
                        revenue_chart,
                        width="stretch"
                    )

                    st.divider()

                    # --------------------------------
                    # PRIORITY CUSTOMER SEGMENT
                    # --------------------------------

                    st.subheader(
                        "🎯 Priority Customer Segment"
                    )

                    st.warning(
                        f"{highest_risk_segment['Segment']} has the "
                        f"highest average predicted churn-risk score "
                        f"of {highest_risk_segment['Average_Churn_Risk']:.2f}."
                    )

                    st.write(
                        f"This segment contains "
                        f"{int(highest_risk_segment['Customer_Count']):,} "
                        f"customers, including "
                        f"{int(highest_risk_segment['High_Risk_Customers']):,} "
                        f"high-risk customers."
                    )

                    st.info(
                        f"{highest_revenue_segment['Segment']} has the "
                        f"highest total monthly charges of "
                        f"${highest_revenue_segment['Total_Monthly_Charges']:,.2f}."
                    )

                    st.divider()

                    # --------------------------------
                    # AI RECOMMENDATIONS
                    # --------------------------------

                    st.subheader(
                        "🤖 Gemini-Powered Business Recommendations"
                    )

                    st.write(
                        "Generate a business report using the verified "
                        "customer comparison results."
                    )

                    if st.button(
                        "Generate AI Customer Retention Recommendations",
                        type="primary",
                        key="generate_advanced_recommendations"
                    ):

                        with st.spinner(
                            "Gemini is analyzing customer segments and generating recommendations..."
                        ):

                            try:

                                recommendations = (
                                    generate_customer_recommendations(
                                        advanced_results
                                    )
                                )

                                st.session_state[
                                    "customer_retention_recommendations"
                                ] = recommendations

                                st.success(
                                    "AI recommendations generated successfully!"
                                )

                            except Exception as recommendation_error:

                                st.error(
                                    "Recommendation generation failed: "
                                    f"{recommendation_error}"
                                )

                    # Display previously generated recommendations.
                    recommendations = st.session_state.get(
                        "customer_retention_recommendations"
                    )

                    if recommendations:

                        st.markdown(
                            recommendations
                        )

                        recommendation_file = (
                            recommendations.encode("utf-8")
                        )

                        st.download_button(
                            label="Download AI Recommendations (Markdown)",
                            data=recommendation_file,
                            file_name="customer_retention_recommendations.md",
                            mime="text/markdown",
                            key="download_advanced_recommendations"
                        )

                    st.divider()

                    # --------------------------------
                    # DOWNLOAD COMPARISON REPORT
                    # --------------------------------

                    st.subheader(
                        "📥 Download Advanced Analysis Reports"
                    )

                    comparison_csv = comparison.to_csv(
                        index=False
                    ).encode("utf-8")

                    combined_csv = combined_customers.to_csv(
                        index=False
                    ).encode("utf-8")

                    download_col1, download_col2 = st.columns(2)

                    with download_col1:

                        st.download_button(
                            label="Download Segment Comparison (CSV)",
                            data=comparison_csv,
                            file_name="advanced_segment_comparison.csv",
                            mime="text/csv"
                        )

                    with download_col2:

                        st.download_button(
                            label="Download Combined Customer Analysis (CSV)",
                            data=combined_csv,
                            file_name="combined_customer_analysis.csv",
                            mime="text/csv"
                        )

                    st.info(
                        "Predicted churn risk is not confirmed customer "
                        "cancellation. Use these results to prioritize "
                        "investigation and validate retention strategies "
                        "against actual customer behavior."
                    )

                except Exception as advanced_error:

                    st.error(
                        f"Advanced customer analysis failed: {advanced_error}"
                    )

            else:

                st.warning(
                    "Advanced Customer Intelligence requires successful "
                    "customer churn prediction and customer segmentation. "
                    "Check the earlier sections for errors."
                )

        else:

            st.info(
                "This module requires a Churn column and the following "
                "segmentation columns: tenure, MonthlyCharges and TotalCharges."
            )

        st.divider()

        # ------------------------------------------------
        # AI DATA ANALYST
        # ------------------------------------------------

        st.header("🤖 AI Data Analyst")

        st.write(
            "Ask questions about your uploaded dataset "
            "using natural language. Gemini understands "
            "your question, and Python performs the calculation."
        )

        user_question = st.text_input(
            "Ask a question about your dataset:",
            placeholder="Example: What is the average monthly charge?"
        )

        if st.button(
            "Analyze Question",
            type="primary"
        ):

            if user_question.strip():

                with st.spinner(
                    "AI is analyzing your question..."
                ):

                    try:

                        answer = analyze_question(
                            df,
                            user_question
                        )

                    except Exception as error:

                        st.error(
                            f"Analysis failed: {error}"
                        )

                        st.stop()

                # ------------------------------------
                # QUESTION
                # ------------------------------------

                st.success(
                    "Analysis completed successfully!"
                )

                st.subheader("Your Question")

                st.write(answer["question"])

                # ------------------------------------
                # ANALYSIS PLAN
                # ------------------------------------

                with st.expander(
                    "View Generated Analysis Plan"
                ):

                    st.json(answer["plan"])

                # ------------------------------------
                # ANALYSIS RESULT
                # ------------------------------------

                st.subheader("📈 Analysis Result")

                st.write(answer["description"])

                result = answer["result"]

                if isinstance(result, (int, float)):

                    st.metric(
                        label="Calculated Result",
                        value=(
                            f"{result:,.2f}"
                            if isinstance(result, float)
                            else f"{result:,}"
                        )
                    )

                elif isinstance(result, dict):

                    result_df = pd.DataFrame(
                        list(result.items()),
                        columns=["Category", "Count"]
                    )

                    st.dataframe(
                        result_df,
                        width="stretch"
                    )

                elif isinstance(result, list):

                    st.dataframe(
                        pd.DataFrame(result),
                        width="stretch"
                    )

                elif isinstance(result, pd.DataFrame):

                    st.dataframe(
                        result,
                        width="stretch"
                    )

                else:

                    st.write(result)

                # ------------------------------------
                # AUTOMATIC VISUALIZATION
                # ------------------------------------

                st.divider()

                st.subheader(
                    "📊 Automatic Data Visualization"
                )

                try:

                    fig = generate_chart(
                        df,
                        answer["plan"],
                        answer["result"]
                    )

                    if fig is not None:

                        st.plotly_chart(
                            fig,
                            width="stretch"
                        )

                    else:

                        st.info(
                            "No suitable visualization "
                            "is available for this analysis."
                        )

                except Exception as chart_error:

                    st.warning(
                        f"Chart generation issue: {chart_error}"
                    )

                # ------------------------------------
                # AI BUSINESS INSIGHTS
                # ------------------------------------

                st.divider()

                st.header(
                    "🧠 AI-Generated Business Insights"
                )

                st.write(
                    "Gemini interprets the verified analysis results "
                    "and provides business findings and recommendations."
                )

                with st.spinner(
                    "Generating business insights..."
                ):

                    try:

                        insights = generate_business_insights(
                            df=df,
                            question=answer["question"],
                            plan=answer["plan"],
                            result=answer["result"],
                            description=answer["description"]
                        )

                        st.markdown(insights)

                        st.success(
                            "Business insights generated successfully!"
                        )

                    except Exception as insight_error:

                        st.warning(
                            "Could not generate business insights: "
                            f"{insight_error}"
                        )

            else:

                st.warning(
                    "Please enter a question before analyzing."
                )

    except Exception as error:

        st.error(
            f"Error processing dataset: {error}"
        )


else:

    # ------------------------------------------------
    # EMPTY STATE
    # ------------------------------------------------

    st.info(
        "Upload a CSV or Excel file from the sidebar to begin."
    )

    st.markdown("""
    ### Current capabilities

    - CSV and Excel uploads
    - Dataset preview
    - Automatic data profiling
    - Missing value detection
    - Duplicate row detection
    - Numerical and categorical column identification
    - Statistical summaries

    ### Customer Analytics

    - Customer churn analysis
    - Contract-wise churn rate calculation
    - Customer retention insights
    - Machine learning churn prediction
    - High, Medium and Low customer risk classification
    - Full-dataset customer risk prediction
    - Customer risk distribution visualization
    - Searchable customer risk table
    - Confusion matrix and model evaluation
    - Downloadable full customer risk report

    ### Customer Segmentation

    - K-Means customer segmentation
    - Four customer behavior segments
    - Silhouette score evaluation
    - Customer segment distribution chart
    - Average monthly charges comparison
    - Customer behavior scatter plot
    - Individual segment filtering
    - Downloadable customer segmentation report

    ### Advanced Customer Intelligence

    - Comparative customer segment analysis
    - High-risk customer distribution by segment
    - Average predicted churn-risk comparison
    - Monthly charges comparison
    - Priority customer segment identification
    - Gemini-powered customer retention recommendations
    - Downloadable advanced analysis reports

    ### AI-Powered Analysis

    - Gemini-powered natural language question understanding
    - Automated Pandas-based data analysis
    - Automatic Plotly chart generation
    - AI-generated business insights
    - Business recommendations
    """)

from dash import html, dcc, register_page
import plotly.express as px
import pandas as pd

# Register the dashboard page
register_page(__name__, path="/")

# Load existing data
predictions_df = pd.read_csv('test_predictions.csv')
feature_importance_df = pd.read_csv('feature_importance.csv')

# Define the layout
layout = html.Div([
    # Page Header
    html.Div([
        html.H1("Churn Prediction Dashboard", className="dashboard-header")
    ], className="header-container"),

    # Business Impact Section
    html.Div([
        html.H2("Business Impact Simulation", className="section-title"),
        html.Div([
            html.Div([
                html.H3("Revenue Saved", className="metric-title"),
                html.P(id="revenue-saved", className="impact-value")
            ], className="impact-card"),

            html.Div([
                html.H3("Cost of False Positives", className="metric-title"),
                html.P(id="cost-fp", className="impact-value")
            ], className="impact-card"),

            html.Div([
                html.H3("Net Business Impact", className="metric-title"),
                html.P(id="net-impact", className="impact-value")
            ], className="impact-card"),
        ], className="impact-container"),
    ], className="impact-section"),

    # Business Impact Customization Section
    html.Div([
        html.H2("Customize Business Impact Parameters", className="section-title"),
        html.Div([
            html.Div([
                html.Label("Total Customers:", className="input-label"),
                dcc.Input(id="input-total-customers", type="number", value=100000, min=1, step=1, className="input-box"),
            ], className="input-group"),
            
            html.Div([
                html.Label("Churn Rate (%):", className="input-label"),
                dcc.Input(id="input-churn-rate", type="number", value=14.5, min=0, max=100, step=0.1, className="input-box"),
            ], className="input-group"),
        ], className="input-row"),
        
        html.Div([
            html.Div([
                html.Label("Revenue per Retained Customer (TP Value):", className="input-label"),
                dcc.Input(id="input-tp-value", type="number", value=26, step=1, className="input-box"),
            ], className="input-group"),

            html.Div([
                html.Label("Cost per False Positive (FP Cost):", className="input-label"),
                dcc.Input(id="input-fp-cost", type="number", value=-10, step=1, className="input-box"),
            ], className="input-group"),
        ], className="input-row"),

        html.Button("Update Business Impact", id="update-impact-btn", className="update-button"),
        
        dcc.Store(id="store-business-params")  # Hidden store to hold input values
    ], className="business-input-container"),

    # Churn Probability Threshold Slider
    html.Div([
        html.H2("Adjust Churn Probability Threshold", className="section-title"),
        dcc.Slider(
            id='threshold-slider',
            min=0.1, max=0.9, step=0.05, value=0.5,  
            marks={i/10: str(i/10) for i in range(1, 10)},
            tooltip={"placement": "bottom", "always_visible": False}
        )
    ], className="slider-container"),

    # Confusion Matrix
    html.Div([
        html.H2("Confusion Matrix", className="section-title"),
        dcc.Graph(id='conf-matrix')
    ], className="conf-matrix-container"),

    # KPI Section
    html.Div([
        html.Div([
            html.H3("Total Customers", className="metric-title"),
            html.P(id="display-total-customers", className="kpi-value")
        ], className="kpi-card"),

        html.Div([
            html.H3("Churn Rate in Test Set", className="metric-title"),
            html.P(f"{predictions_df['Actual Churn'].mean()*100:.2f}%", className="kpi-value")
        ], className="kpi-card"),

        html.Div([
            html.H3("Predicted Churn Rate", className="metric-title"),
            html.P(id="predicted-churn-rate", className="kpi-value")
        ], className="kpi-card"),
    ], className="kpi-container", style={"display": "flex", "justify-content": "space-between", "gap": "20px"}),

    # Feature Importance Chart
    html.Div([
        html.H2("Feature Importance", className="section-title"),
        dcc.Graph(
            figure=px.bar(
                feature_importance_df.head(10),
                x='Importance', y='Feature', orientation='h',
                title="Top 10 Features Influencing Churn",
                labels={'Importance': 'Importance Score', 'Feature': 'Feature Name'},
                height=500
            ).update_layout(yaxis={'categoryorder': 'total ascending'})
        )
    ], className="chart-container"),
])

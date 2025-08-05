from dash import Dash, dcc, html, page_container, Input, Output, State
import dash
import pandas as pd
import joblib
import plotly.graph_objects as go
from sklearn.metrics import confusion_matrix

# Load the trained model and data
model = joblib.load('churn_model.joblib')
predictions_df = pd.read_csv('test_predictions.csv')
feature_importance_df = pd.read_csv('feature_importance.csv')

# Default Business impact parameters
DEFAULT_TOTAL_CUSTOMERS = 100000
DEFAULT_TP_VALUE = 26 
DEFAULT_FP_COST = -10 
DEFAULT_CHURN_RATE = 14.5

# Initialize Dash app with multiple pages
app = Dash(__name__, use_pages=True)

# Define custom styling
NAVBAR_STYLE = {
    "background": "linear-gradient(to right, #00274D, #004C99)",
    "padding": "15px",
    "textAlign": "center",
    "fontSize": "20px",
    "color": "white",
    "fontWeight": "bold",
    "display": "flex",
    "justifyContent": "center",
    "gap": "20px"
}

LINK_STYLE = {
    "color": "white",
    "textDecoration": "none",
    "padding": "10px 15px",
    "borderRadius": "5px",
    "transition": "0.3s",
    "background": "transparent"
}

LINK_HOVER_STYLE = {
    "background": "#0055CC",
    "borderRadius": "5px"
}

CONTENT_STYLE = {
    "width": "85%",
    "margin": "auto",
    "padding": "20px"
}

# Define Layout
app.layout = html.Div([
    html.Div([
        dcc.Link('Dashboard', href='/', style=LINK_STYLE),
        dcc.Link('Customer Estimator', href='/customer-estimator', style=LINK_STYLE),
        dcc.Link('Churn Prevention', href='/llm-insights', style=LINK_STYLE),
    ], style=NAVBAR_STYLE),

    dcc.Store(id='store-business-params', data={
        "total_customers": DEFAULT_TOTAL_CUSTOMERS,
        "tp_value": DEFAULT_TP_VALUE,
        "fp_cost": DEFAULT_FP_COST,
        "churn_rate": DEFAULT_CHURN_RATE
    }),

    html.Div([page_container], style=CONTENT_STYLE),
])

# Callbacks
@app.callback(
    [Output('conf-matrix', 'figure'),
     Output('predicted-churn-rate', 'children'),
     Output('revenue-saved', 'children'),
     Output('cost-fp', 'children'),
     Output('net-impact', 'children'),
     Output('display-total-customers', 'children')],
    [Input('threshold-slider', 'value'),
     Input('update-impact-btn', 'n_clicks')],
    [State('input-total-customers', 'value'),
     State('input-churn-rate', 'value'),
     State('input-tp-value', 'value'),
     State('input-fp-cost', 'value')]
)
def update_dashboard(threshold, n_clicks, total_customers, churn_rate, tp_value, fp_cost):
    if not total_customers or not tp_value or not fp_cost or not churn_rate:
        total_customers, tp_value, fp_cost, churn_rate = DEFAULT_TOTAL_CUSTOMERS, DEFAULT_TP_VALUE, DEFAULT_FP_COST, DEFAULT_CHURN_RATE

    churn_rate /= 100  
    
    predictions_df['Dynamic Predicted Churn'] = (predictions_df['Churn Probability'] >= threshold).astype(int)
    cm = confusion_matrix(predictions_df['Actual Churn'], predictions_df['Dynamic Predicted Churn'])
    
    tn, fp, fn, tp = (cm.ravel() if cm.shape == (2,2) else (0,0,0,0))
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0
    fp_rate = fp / len(predictions_df)
    
    tp_rate = tp / predictions_df['Actual Churn'].sum() if predictions_df['Actual Churn'].sum() > 0 else 0
    tp_scaled = int(tp_rate * total_customers * churn_rate)
    fp_scaled = int(fp_rate * total_customers)
    
    scaled_revenue_saved = tp_scaled * tp_value
    scaled_cost_fp = fp_scaled * fp_cost
    net_impact = scaled_revenue_saved + scaled_cost_fp
    
    conf_matrix_fig = go.Figure(
        data=go.Heatmap(
            z=[[tn, fp], [fn, tp]],
            x=["Predicted No Churn", "Predicted Churn"],
            y=["Actual No Churn", "Actual Churn"],
            colorscale="Blues",
            showscale=True
        )
    )

    conf_matrix_fig.update_layout(
        title=f"Confusion Matrix (Threshold = {threshold:.2f})",
        xaxis_title="Predicted",
        yaxis_title="Actual",
        annotations=[
            dict(x=j, y=i, text=f"{cm[i, j]}", showarrow=False, font=dict(size=16, color="black"))
            for i in range(2) for j in range(2)
        ]
    )

    return (conf_matrix_fig, 
            f"{predictions_df['Dynamic Predicted Churn'].mean()*100:.2f}%",
            f"${scaled_revenue_saved:,.0f}",
            f"${scaled_cost_fp:,.0f}",
            f"${net_impact:,.0f}",
            f"{total_customers:,}")

if __name__ == '__main__':
    app.run_server(debug=True)

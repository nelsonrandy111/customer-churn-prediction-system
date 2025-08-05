from dash import html, dcc, register_page, Input, Output, State, callback
import pandas as pd
import joblib
import numpy as np

# Register the page with Dash
register_page(__name__, path="/customer-estimator")

# Load the trained model
model = joblib.load("churn_model.joblib")

us_states = [
    "AL", "AK", "AZ", "AR", "CA", "CO", "CT", "DE", "FL", "GA",
    "HI", "ID", "IL", "IN", "IA", "KS", "KY", "LA", "ME", "MD",
    "MA", "MI", "MN", "MS", "MO", "MT", "NE", "NV", "NH", "NJ",
    "NM", "NY", "NC", "ND", "OH", "OK", "OR", "PA", "RI", "SC",
    "SD", "TN", "TX", "UT", "VT", "VA", "WA", "WV", "WI", "WY"
]

# Define the layout
layout = html.Div([
    html.H1("Customer Churn Estimator", className="page-header"),

    # Form Container
    html.Div([
        html.H2("Customer Information", className="form-title"),

        # Categorical Inputs Section
        html.Div([
            html.Label("State", className="input-label"),
            dcc.Dropdown(
                id="input-state",
                options=[{"label": state, "value": state} for state in us_states],
                placeholder="Select State",
                className="dropdown"
            ),

            html.Label("International Plan", className="input-label"),
            dcc.Dropdown(
                id="input-intl-plan",
                options=[{"label": "Yes", "value": "Yes"}, {"label": "No", "value": "No"}],
                placeholder="Select Yes/No",
                className="dropdown"
            ),

            html.Label("Voice Mail Plan", className="input-label"),
            dcc.Dropdown(
                id="input-vm-plan",
                options=[{"label": "Yes", "value": "Yes"}, {"label": "No", "value": "No"}],
                placeholder="Select Yes/No",
                className="dropdown"
            ),

            html.Label("Area Code", className="input-label"),
            dcc.Input(id="input-area-code", type="number", placeholder="Enter Area Code", min=200, max=99999, step=1, className="input-box"),
        ], className="input-section"),

        # Numerical Inputs (Sliders)
        html.Div([
    html.Label("Account Length", className="input-label"),
    dcc.Slider(id="input-account-length", min=0, max=250, step=1, value=50,
               marks={i: str(i) for i in range(0, 251, 25)}, className="slider"),

    html.Label("Number of Voicemail Messages", className="input-label"),
    dcc.Slider(id="input-num-vmail", min=0, max=50, step=1, value=5,
               marks={i: str(i) for i in range(0, 51, 5)}, className="slider"),

    html.Label("Total Day Minutes", className="input-label"),
    dcc.Slider(id="input-total-day-min", min=0, max=400, step=1, value=200,
               marks={i: str(i) for i in range(0, 401, 40)}, className="slider"),

    html.Label("Total Day Calls", className="input-label"),
    dcc.Slider(id="input-total-day-calls", min=0, max=200, step=1, value=100,
               marks={i: str(i) for i in range(0, 201, 20)}, className="slider"),

    html.Label("Total Day Charge", className="input-label"),
    dcc.Slider(id="input-total-day-charge", min=0, max=50, step=0.1, value=25,
               marks={i: str(i) for i in range(0, 51, 5)}, className="slider"),

    html.Label("Total Evening Minutes", className="input-label"),
    dcc.Slider(id="input-total-eve-min", min=0, max=400, step=1, value=200,
               marks={i: str(i) for i in range(0, 401, 40)}, className="slider"),

    html.Label("Total Evening Calls", className="input-label"),
    dcc.Slider(id="input-total-eve-calls", min=0, max=200, step=1, value=100,
               marks={i: str(i) for i in range(0, 201, 20)}, className="slider"),

    html.Label("Total Evening Charge", className="input-label"),
    dcc.Slider(id="input-total-eve-charge", min=0, max=50, step=0.1, value=25,
               marks={i: str(i) for i in range(0, 51, 5)}, className="slider"),

    html.Label("Total Night Minutes", className="input-label"),
    dcc.Slider(id="input-total-night-min", min=0, max=400, step=1, value=200,
               marks={i: str(i) for i in range(0, 401, 40)}, className="slider"),

    html.Label("Total Night Calls", className="input-label"),
    dcc.Slider(id="input-total-night-calls", min=0, max=200, step=1, value=100,
               marks={i: str(i) for i in range(0, 201, 20)}, className="slider"),

    html.Label("Total Night Charge", className="input-label"),
    dcc.Slider(id="input-total-night-charge", min=0, max=50, step=0.1, value=25,
               marks={i: str(i) for i in range(0, 51, 5)}, className="slider"),

    html.Label("Total International Minutes", className="input-label"),
    dcc.Slider(id="input-total-intl-min", min=0, max=50, step=0.1, value=10,
               marks={i: str(i) for i in range(0, 51, 5)}, className="slider"),

    html.Label("Total International Calls", className="input-label"),
    dcc.Slider(id="input-total-intl-calls", min=0, max=20, step=1, value=5,
               marks={i: str(i) for i in range(0, 21, 2)}, className="slider"),

    html.Label("Total International Charge", className="input-label"),
    dcc.Slider(id="input-total-intl-charge", min=0, max=10, step=0.1, value=5,
               marks={i: str(i) for i in range(0, 11, 1)}, className="slider"),

    html.Label("Customer Service Calls", className="input-label"),
    dcc.Slider(id="input-cust-serv-calls", min=0, max=10, step=1, value=2,
               marks={i: str(i) for i in range(0, 11, 1)}, className="slider"),
], className="input-section"),

        # Prediction Button
        html.Button("Predict Churn", id="predict-button", n_clicks=0, className="predict-button"),

        # Output Section
        html.Div(id="output-churn-prediction", className="output-box")
    ], className="form-container")
])


# Callback for Prediction Logic (Ensuring All Inputs Are Used)
@callback(
    Output("output-churn-prediction", "children"),
    Input("predict-button", "n_clicks"),
    State("input-state", "value"),
    State("input-intl-plan", "value"),
    State("input-vm-plan", "value"),
    State("input-area-code", "value"),
    State("input-account-length", "value"),
    State("input-num-vmail", "value"),
    State("input-total-day-min", "value"),
    State("input-total-day-calls", "value"),
    State("input-total-day-charge", "value"),
    State("input-total-eve-min", "value"),
    State("input-total-eve-calls", "value"),
    State("input-total-eve-charge", "value"),
    State("input-total-night-min", "value"),
    State("input-total-night-calls", "value"),
    State("input-total-night-charge", "value"),
    State("input-total-intl-min", "value"),
    State("input-total-intl-calls", "value"),
    State("input-total-intl-charge", "value"),
    State("input-cust-serv-calls", "value")
)
def predict_churn(n_clicks, state, intl_plan, vm_plan, area_code, *numerical_inputs):
    if n_clicks == 0:
        return ""

    if None in [state, intl_plan, vm_plan, area_code] + list(numerical_inputs):
        return "⚠️ Please fill in all fields."

    input_data = pd.DataFrame([{
        "State": state,
        "International plan": intl_plan,
        "Voice mail plan": vm_plan,
        "Area code": area_code,
        "Account length": numerical_inputs[0],
        "Number vmail messages": numerical_inputs[1],
        "Total day minutes": numerical_inputs[2],
        "Total day calls": numerical_inputs[3],
        "Total day charge": numerical_inputs[4],
        "Total eve minutes": numerical_inputs[5],
        "Total eve calls": numerical_inputs[6],
        "Total eve charge": numerical_inputs[7],
        "Total night minutes": numerical_inputs[8],
        "Total night calls": numerical_inputs[9],
        "Total night charge": numerical_inputs[10],
        "Total intl minutes": numerical_inputs[11],
        "Total intl calls": numerical_inputs[12],
        "Total intl charge": numerical_inputs[13],
        "Customer service calls": numerical_inputs[14]
    }])

    churn_prob = model.predict_proba(input_data)[:, 1][0]

    return f"Predicted Churn Probability: {churn_prob:.2%}"

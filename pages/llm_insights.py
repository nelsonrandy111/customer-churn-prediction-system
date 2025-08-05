from dash import html, dcc, register_page, Input, Output, State, callback
import pandas as pd
import cohere
import os
import json

# Register page
register_page(__name__, path="/llm-insights")

# Load real customer data from CSV
try:
    customer_data = pd.read_csv("test_predictions.csv")
except Exception as e:
    customer_data = pd.DataFrame()
    print(f"Error loading customer data: {e}")

# Cohere API setup
import os
from dotenv import load_dotenv

load_dotenv()
cohere_api_key = os.getenv('COHERE_API_KEY')
if cohere_api_key:
    co = cohere.Client(cohere_api_key)
else:
    co = None

layout = html.Div([
    html.H1("Churn Prevention Strategy Generator", className="page-header"),

    html.Div([
        html.Label("Select a Customer", className="input-label"),
        dcc.Dropdown(
            id="customer-select",
            options=[{"label": f"Customer #{i}", "value": i} for i in customer_data.index] if not customer_data.empty else [],
            placeholder="Choose a customer",
            className="dropdown"
        ),

        html.Button("Generate Insight", id="generate-btn", n_clicks=0, className="predict-button"),

        html.Div(id="llm-output", className="output-box")
    ], className="form-container")
])

@callback(
    Output("llm-output", "children"),
    Input("generate-btn", "n_clicks"),
    State("customer-select", "value")
)
def generate_llm_insight(n_clicks, customer_id):
    if n_clicks == 0 or customer_id is None or customer_data.empty:
        return ""

    row = customer_data.loc[customer_id]

    # Construct the prompt
    prompt = f"""
    A customer from state {row['State']} has the following characteristics:
    - International Plan: {row['International plan']}
    - Voice Mail Plan: {row['Voice mail plan']}
    - Total Day Minutes: {row['Total day minutes']}
    - Total Intl Calls: {row['Total intl calls']}
    - Customer Service Calls: {row['Customer service calls']}
    - Churn Probability: {row['Churn Probability']:.2f}

    First, state whether the customer is likely to churn based on the Churn Probability, and mention that probability as percentage in your response.

    If the customer is likely to churn (e.g. probability > 0.5), explain the most likely reasons why, based on the customer features provided (do not use any column named 'Actual Churn' or 'Predicted Churn'), and suggest 3 specific, actionable strategies to retain them.

    If the customer is not likely to churn, explain why the customer appears to be loyal or at low risk, and suggest 3 points of improvement that could further reduce their churn risk or improve their experience.

    Please return only a valid JSON object without any markdown, explanation, or code fencing. Just the raw JSON like:
    {{
        "churn_likelihood": "...",
        "reason": "...",
        "strategy_1": "...",
        "strategy_2": "...",
        "strategy_3": "..."
    }}
    """

    if co is None:
        return html.Div([
            html.P("⚠️ Cohere API key not configured. Please set COHERE_API_KEY in your .env file.", style={"color": "red"}),
        ])
    
    try:
        response = co.chat(
            model="command-r",
            message=prompt,
            temperature=0.7
        )
        text_output = response.text.strip()

        # Remove code fencing if present
        if text_output.startswith("```"):
            text_output = text_output.split("```")[-2].strip()

        # Debug print
        print("LLM Response:", text_output)

        try:
            parsed = json.loads(text_output)
        except json.JSONDecodeError:
            return html.Div([
                html.P("⚠️ The LLM response was not in valid JSON format.", style={"color": "red"}),
                html.Pre(response.text, style={"whiteSpace": "pre-wrap", "background": "#f9f9f9", "padding": "10px"})
            ])

        return html.Div([
            html.H3("Churn Likelihood", className="metric-title"),
            html.P(parsed.get("churn_likelihood", "Not provided."), className="impact-value"),

            html.H3("Reasoning", className="metric-title"),
            html.P(parsed.get("reason", "Not provided."), className="reason-text"),

            html.H3("Suggested Strategies", className="metric-title"),
            html.Ul([
                html.Li(parsed.get("strategy_1", "No strategy provided.")),
                html.Li(parsed.get("strategy_2", "No strategy provided.")),
                html.Li(parsed.get("strategy_3", "No strategy provided.")),
            ], className="strategy-list")
        ])

    except Exception as e:
        return html.Div([
            html.P("⚠️ Error generating insights:", style={"color": "red"}),
            html.Pre(str(e), style={"whiteSpace": "pre-wrap", "background": "#f9f9f9", "padding": "10px"})
        ])

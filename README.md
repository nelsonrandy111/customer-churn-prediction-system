# Customer Churn Prediction System

A comprehensive machine learning-based customer churn prediction and prevention system built with Dash. This application helps telecommunications companies identify at-risk customers and provides actionable insights for customer retention.

## Features

- **Multi-page Dashboard**: Interactive web interface with business intelligence
- **Individual Customer Analysis**: Real-time churn probability prediction
- **Business Impact Simulation**: Revenue impact calculations with customizable parameters
- **AI-Powered Insights**: LLM-generated retention strategies
- **Model Performance Monitoring**: Confusion matrix and feature importance analysis

## Architecture

- **Frontend**: Dash (Python web framework)
- **Backend**: Python with scikit-learn
- **Machine Learning**: Random Forest Classifier
- **AI Integration**: Cohere API for strategic insights
- **Data Processing**: Pandas for data manipulation
- **Visualization**: Plotly for interactive charts

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/customer-churn-prediction.git
cd customer-churn-prediction
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env file with your API keys
```

5. Run the application:
```bash
python app.py
```

The application will be available at `http://localhost:8050`

## Configuration

### Environment Variables

Create a `.env` file in the root directory with the following variables:

```
COHERE_API_KEY=your_cohere_api_key_here
```

### Model Training

To retrain the model with new data:

1. Place your dataset in the root directory
2. Run the Jupyter notebook: `churn_random_forest.ipynb`
3. The trained model will be saved as `churn_model.joblib`

## Usage

### Dashboard

The main dashboard provides:
- Business impact metrics (revenue saved, costs, net impact)
- Confusion matrix with adjustable threshold
- Feature importance visualization
- Key performance indicators

### Customer Estimator

Input customer information to get:
- Real-time churn probability prediction
- Interactive sliders for numerical features
- Dropdown menus for categorical features

### Churn Prevention

Select customers to receive:
- AI-generated retention strategies
- Risk assessment analysis
- Personalized recommendations

## Data Schema

### Input Features

**Categorical Features:**
- State (US state abbreviation)
- International plan (Yes/No)
- Voice mail plan (Yes/No)
- Area code

**Numerical Features:**
- Account length (months)
- Number of voicemail messages
- Total day/evening/night minutes and calls
- Total day/evening/night charges
- Total international minutes, calls, and charges
- Customer service calls

### Output

- Churn probability (0-1)
- Predicted churn status (Yes/No)
- Business impact calculations

## Model Performance

The Random Forest model achieves:
- Cross-validated ROC-AUC scores
- Optimized hyperparameters for telecom data
- Feature importance ranking
- Confusion matrix analysis

## Business Impact

The system calculates business impact using:
- **TP Value**: Revenue saved per retained customer ($26)
- **FP Cost**: Cost per false positive intervention (-$10)
- **Default Population**: 100,000 customers
- **Default Churn Rate**: 14.5%

## API Integration

### Cohere API

The application integrates with Cohere's LLM API to generate:
- Customer-specific retention strategies
- Risk assessment explanations
- Actionable recommendations

To use this feature:
1. Sign up for a Cohere account
2. Obtain your API key
3. Add it to your `.env` file

## Development

### Project Structure

```
customer-churn-prediction/
├── app.py                 # Main application entry point
├── pages/                 # Dash page modules
│   ├── dashboard.py       # Main dashboard
│   ├── customer_estimator.py  # Individual customer analysis
│   └── llm_insights.py    # AI-powered insights
├── assets/                # Static assets
│   └── style.css         # Custom styling
├── churn_random_forest.ipynb  # Model training notebook
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
└── README.md             # This file
```

### Adding New Features

1. Create new page modules in the `pages/` directory
2. Register pages using `register_page(__name__, path="/your-path")`
3. Add navigation links in `app.py`
4. Update styling in `assets/style.css`

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Telecom dataset for training and testing
- Cohere for LLM integration
- Dash community for web framework
- Scikit-learn for machine learning capabilities

## Support

For support and questions:
- Open an issue on GitHub
- Check the documentation in the Jupyter notebook
- Review the code comments for implementation details

## Roadmap

- [ ] Add more machine learning models
- [ ] Implement A/B testing framework
- [ ] Add customer segmentation features
- [ ] Integrate with CRM systems
- [ ] Add real-time data streaming
- [ ] Implement model versioning 
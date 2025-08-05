# Deployment Guide

This guide covers deploying the Customer Churn Prediction System to various platforms.

## Local Development

### Prerequisites

- Python 3.8 or higher
- pip package manager
- Git

### Quick Start

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/customer-churn-prediction.git
   cd customer-churn-prediction
   ```

2. Run the setup script:
   ```bash
   python setup.py
   ```

3. Activate virtual environment:
   ```bash
   # On Windows
   venv\Scripts\activate
   
   # On Unix/Linux/MacOS
   source venv/bin/activate
   ```

4. Configure environment variables:
   ```bash
   # Edit .env file with your API keys
   nano .env
   ```

5. Run the application:
   ```bash
   python app.py
   ```

6. Open http://localhost:8050 in your browser

## Production Deployment

### Using Gunicorn (Recommended)

1. Install Gunicorn:
   ```bash
   pip install gunicorn
   ```

2. Create a WSGI entry point (`wsgi.py`):
   ```python
   from app import app

   if __name__ == "__main__":
       app.run()
   ```

3. Run with Gunicorn:
   ```bash
   gunicorn -w 4 -b 0.0.0.0:8050 wsgi:app.server
   ```

### Using Docker

1. Create a Dockerfile:
   ```dockerfile
   FROM python:3.9-slim

   WORKDIR /app

   COPY requirements.txt .
   RUN pip install -r requirements.txt

   COPY . .

   EXPOSE 8050

   CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:8050", "wsgi:app.server"]
   ```

2. Build and run:
   ```bash
   docker build -t churn-prediction .
   docker run -p 8050:8050 churn-prediction
   ```

### Cloud Deployment

#### Heroku

1. Create a `Procfile`:
   ```
   web: gunicorn -w 4 -b 0.0.0.0:$PORT wsgi:app.server
   ```

2. Set environment variables in Heroku dashboard

3. Deploy:
   ```bash
   heroku create your-app-name
   git push heroku main
   ```

#### AWS EC2

1. Launch an EC2 instance
2. Install Python and dependencies
3. Set up environment variables
4. Use systemd service for auto-restart

#### Google Cloud Platform

1. Use App Engine or Cloud Run
2. Configure environment variables
3. Deploy using gcloud CLI

## Environment Variables

### Required Variables

- `COHERE_API_KEY`: Your Cohere API key for AI insights

### Optional Variables

- `DEBUG`: Set to True for development (default: False)
- `HOST`: Server host (default: localhost)
- `PORT`: Server port (default: 8050)

## Security Considerations

1. **API Keys**: Never commit API keys to version control
2. **Environment Variables**: Use environment variables for sensitive data
3. **HTTPS**: Use HTTPS in production
4. **Input Validation**: Validate all user inputs
5. **Rate Limiting**: Implement rate limiting for API endpoints

## Performance Optimization

1. **Caching**: Implement caching for model predictions
2. **Database**: Use a database for storing user data
3. **Load Balancing**: Use multiple workers with Gunicorn
4. **CDN**: Use a CDN for static assets

## Monitoring

1. **Logging**: Implement proper logging
2. **Health Checks**: Add health check endpoints
3. **Metrics**: Monitor application performance
4. **Error Tracking**: Use error tracking services

## Troubleshooting

### Common Issues

1. **Port Already in Use**:
   ```bash
   # Find process using port 8050
   lsof -i :8050
   # Kill the process
   kill -9 <PID>
   ```

2. **Missing Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **API Key Issues**:
   - Verify API key is set in environment variables
   - Check API key permissions and quotas

4. **Model Loading Errors**:
   - Ensure model files are in the correct location
   - Check file permissions

### Logs

Check application logs for errors:
```bash
# If using Gunicorn
tail -f gunicorn.log

# If using systemd
journalctl -u your-service-name -f
```

## Support

For deployment issues:
1. Check the troubleshooting section
2. Review application logs
3. Open an issue on GitHub
4. Check the documentation 
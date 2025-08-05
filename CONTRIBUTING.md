# Contributing to Customer Churn Prediction System

Thank you for your interest in contributing to the Customer Churn Prediction System! This document provides guidelines and information for contributors.

## Code of Conduct

This project and everyone participating in it is governed by our Code of Conduct. By participating, you are expected to uphold this code.

## How Can I Contribute?

### Reporting Bugs

- Use the GitHub issue tracker
- Include a clear and descriptive title
- Provide detailed steps to reproduce the issue
- Include system information (OS, Python version, etc.)
- Describe the expected behavior and what actually happened

### Suggesting Enhancements

- Use the GitHub issue tracker with the "enhancement" label
- Provide a clear description of the proposed feature
- Explain why this enhancement would be useful
- Include mockups or examples if applicable

### Pull Requests

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests if applicable
5. Ensure all tests pass
6. Commit your changes with clear commit messages
7. Push to your branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

## Development Setup

### Prerequisites

- Python 3.8 or higher
- Git
- pip

### Local Development

1. Fork and clone the repository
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
   cp env.example .env
   # Edit .env with your API keys
   ```
5. Run the application:
   ```bash
   python app.py
   ```

## Code Style

### Python

- Follow PEP 8 style guidelines
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions small and focused
- Use type hints where appropriate

### Dash Components

- Use consistent naming conventions
- Keep components modular and reusable
- Add proper error handling
- Include loading states where appropriate

### CSS

- Use consistent naming conventions
- Keep styles organized and commented
- Avoid inline styles when possible
- Use responsive design principles

## Testing

### Running Tests

```bash
# Install test dependencies
pip install pytest pytest-dash

# Run tests
pytest
```

### Writing Tests

- Write tests for new features
- Ensure good test coverage
- Use descriptive test names
- Mock external dependencies

## Documentation

### Code Documentation

- Add docstrings to all functions and classes
- Include parameter descriptions
- Provide usage examples
- Update README.md for new features

### API Documentation

- Document any new API endpoints
- Include request/response examples
- Update environment variable documentation

## Commit Messages

Use clear and descriptive commit messages:

- Use the present tense ("Add feature" not "Added feature")
- Use the imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit the first line to 72 characters or less
- Reference issues and pull requests after the first line

Example:
```
Add customer segmentation feature

- Implement K-means clustering for customer groups
- Add visualization for segment analysis
- Update dashboard with segment metrics

Fixes #123
```

## Pull Request Process

1. Update the README.md with details of changes if applicable
2. Update the requirements.txt if adding new dependencies
3. Ensure the code follows the project's style guidelines
4. Add tests for new functionality
5. Update documentation as needed
6. The PR will be merged once you have the sign-off of at least one maintainer

## Release Process

1. Update version numbers in relevant files
2. Update CHANGELOG.md with new features and fixes
3. Create a release tag
4. Update documentation for new features

## Questions or Need Help?

- Open an issue on GitHub
- Check existing issues and pull requests
- Review the documentation in the README.md

Thank you for contributing to the Customer Churn Prediction System! 
#!/usr/bin/env python3
"""
Basic tests for Customer Churn Prediction System
"""

import unittest
import pandas as pd
import os
from pathlib import Path

class TestChurnPredictionSystem(unittest.TestCase):
    
    def setUp(self):
        """Set up test fixtures"""
        self.data_path = "test_predictions.csv"
        self.model_path = "churn_model.joblib"
        self.feature_importance_path = "feature_importance.csv"
    
    def test_data_files_exist(self):
        """Test that required data files exist"""
        self.assertTrue(Path(self.data_path).exists(), 
                       f"Data file {self.data_path} not found")
        self.assertTrue(Path(self.feature_importance_path).exists(), 
                       f"Feature importance file {self.feature_importance_path} not found")
    
    def test_model_file_exists(self):
        """Test that the trained model file exists"""
        self.assertTrue(Path(self.model_path).exists(), 
                       f"Model file {self.model_path} not found")
    
    def test_data_structure(self):
        """Test that the data has the expected structure"""
        if Path(self.data_path).exists():
            df = pd.read_csv(self.data_path)
            expected_columns = [
                'State', 'Account length', 'Area code', 'International plan',
                'Voice mail plan', 'Number vmail messages', 'Total day minutes',
                'Total day calls', 'Total day charge', 'Total eve minutes',
                'Total eve calls', 'Total eve charge', 'Total night minutes',
                'Total night calls', 'Total night charge', 'Total intl minutes',
                'Total intl calls', 'Total intl charge', 'Customer service calls',
                'Actual Churn', 'Predicted Churn', 'Churn Probability'
            ]
            
            for col in expected_columns:
                self.assertIn(col, df.columns, f"Column {col} not found in data")
    
    def test_feature_importance_structure(self):
        """Test that feature importance data has expected structure"""
        if Path(self.feature_importance_path).exists():
            df = pd.read_csv(self.feature_importance_path)
            expected_columns = ['Feature', 'Importance']
            
            for col in expected_columns:
                self.assertIn(col, df.columns, f"Column {col} not found in feature importance data")
    
    def test_environment_setup(self):
        """Test that environment variables can be loaded"""
        try:
            from dotenv import load_dotenv
            load_dotenv()
            # Test that we can access environment variables
            api_key = os.getenv('COHERE_API_KEY')
            # This should not raise an error even if the key is not set
            self.assertIsInstance(api_key, (str, type(None)))
        except ImportError:
            self.skipTest("python-dotenv not installed")

if __name__ == '__main__':
    unittest.main() 
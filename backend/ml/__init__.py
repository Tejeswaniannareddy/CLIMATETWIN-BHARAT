"""
Machine Learning package for ClimateTwin-Bharat.

Contains:
- Training pipelines
- Model evaluation
- Prediction services
"""

__version__ = "1.0.0"

from .prediction_pipeline import PredictionPipeline

__all__ = [
    "PredictionPipeline"
]
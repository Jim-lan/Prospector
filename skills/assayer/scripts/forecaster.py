from typing import List, Dict, Any
import datetime

def calculate_linear_regression(x_values: List[int], y_values: List[float]):
    """Calculates slope (m) and intercept (b) for y = mx + b"""
    n = len(x_values)
    if n == 0:
        return 0, 0
    
    sum_x = sum(x_values)
    sum_y = sum(y_values)
    sum_xy = sum(x*y for x, y in zip(x_values, y_values))
    sum_xx = sum(x*x for x in x_values)
    
    denominator = (n * sum_xx - sum_x * sum_x)
    if denominator == 0:
        return 0, sum_y / n
        
    m = (n * sum_xy - sum_x * sum_y) / denominator
    b = (sum_y - m * sum_x) / n
    
    return m, b

import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')))
from skills.pii_masker.scripts.masker import PIIMasker

def forecast_trends(history: List[Dict[str, Any]], months_to_project: int = 3) -> Dict[str, Any]:
    """
    Analyzes historical investment data and projects future values.
    
    Args:
        history: List of dicts, e.g., [{"date": "2023-01", "value": 1000}, ...]
        months_to_project: Number of future months to predict.
        
    Returns:
        Dict: Forecast summary and projected data points.
    """
    # 1. SECURITY: Apply PII Masking to History
    masker = PIIMasker()
    # We serialize to JSON string to mask, then reload
    import json
    history_str = json.dumps({"history": history})
    secure_history_str = masker.mask_text_only(history_str)
    history = json.loads(secure_history_str)["history"]
    # Sort by date
    try:
        sorted_history = sorted(history, key=lambda x: x['date'])
    except KeyError:
        return {"error": "Invalid history format. Missing 'date' key."}
    
    # Prepare data for regression (X = month index, Y = value)
    x = list(range(len(sorted_history)))
    y = [float(item['value']) for item in sorted_history]
    
    if len(y) < 2:
        return {"error": "Not enough data points for forecasting (need at least 2)."}
    
    m, b = calculate_linear_regression(x, y)
    
    # Project future
    projections = []
    last_date_str = sorted_history[-1]['date']
    # Simple month increment (assuming YYYY-MM)
    last_year, last_month = map(int, last_date_str.split('-'))
    
    current_x = x[-1]
    
    for i in range(1, months_to_project + 1):
        next_x = current_x + i
        predicted_y = m * next_x + b
        
        # Calculate next date
        next_month = last_month + i
        next_year = last_year + (next_month - 1) // 12
        next_month = (next_month - 1) % 12 + 1
        date_str = f"{next_year}-{next_month:02d}"
        
        projections.append({
            "date": date_str,
            "predicted_value": round(predicted_y, 2),
            "confidence": "Low (Linear Projection)" # Placeholder for actual confidence
        })
        
    trend = "Stable"
    if m > 0.1: trend = "Upward"
    elif m < -0.1: trend = "Downward"
    
    return {
        "analysis": {
            "trend": trend,
            "slope": round(m, 4),
            "average_value": round(sum(y)/len(y), 2)
        },
        "projections": projections
    }

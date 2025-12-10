from fastapi import APIRouter, Depends
from typing import List
from app.models.user import User
from app.schemas.analytics import AnalyticsResponse, MetricData, HeatmapData
from app.api.v1.deps import get_current_active_user
from app.config.database import db

router = APIRouter(prefix="/analytics", tags=["Analytics"])

@router.get("/", response_model=AnalyticsResponse)
async def get_analytics(current_user: User = Depends(get_current_active_user)):
    """
    Get analytics data for the dashboard
    """
    # In a real application, you would fetch real analytics data
    # For now, we'll return mock data that matches the frontend expectations
    
    # Mock metrics data
    metrics = [
        MetricData(label="Posts Generated", value="0", change="+0%"),
        MetricData(label="Engagement Rate", value="0%", change="+0%"),
        MetricData(label="Scheduled Posts", value="0", change="+0"),
        MetricData(label="Total Reach", value="0", change="+0%"),
    ]
    
    # Mock heatmap data
    heatmap_data = [
        HeatmapData(day="Mon", hours=[2, 3, 5, 8, 6, 4, 3, 5, 7, 9, 8, 6, 5, 7, 9, 8, 6, 4, 3, 2, 1, 1, 1, 1]),
        HeatmapData(day="Tue", hours=[1, 2, 4, 7, 5, 3, 2, 4, 6, 8, 7, 5, 4, 6, 8, 7, 5, 3, 2, 1, 1, 1, 1, 1]),
        HeatmapData(day="Wed", hours=[2, 3, 5, 8, 6, 4, 3, 5, 7, 9, 8, 6, 5, 7, 9, 8, 6, 4, 3, 2, 1, 1, 1, 1]),
        HeatmapData(day="Thu", hours=[1, 2, 4, 7, 5, 3, 2, 4, 6, 8, 7, 5, 4, 6, 8, 7, 5, 3, 2, 1, 1, 1, 1, 1]),
        HeatmapData(day="Fri", hours=[2, 3, 5, 8, 6, 4, 3, 5, 7, 9, 8, 6, 5, 7, 8, 7, 5, 3, 2, 1, 1, 1, 1, 1]),
        HeatmapData(day="Sat", hours=[1, 1, 2, 3, 2, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 4, 3, 2, 2, 1, 1, 1, 1, 1]),
        HeatmapData(day="Sun", hours=[1, 1, 1, 2, 2, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 4, 3, 2, 2, 1, 1, 1, 1, 1]),
    ]
    
    return AnalyticsResponse(metrics=metrics, heatmap_data=heatmap_data)

@router.get("/metrics")
async def get_metrics(current_user: User = Depends(get_current_active_user)):
    """
    Get key metrics for dashboard
    """
    # Mock metrics data
    metrics = [
        {"label": "Posts Generated", "value": "0", "change": "+0%"},
        {"label": "Engagement Rate", "value": "0%", "change": "+0%"},
        {"label": "Scheduled Posts", "value": "0", "change": "+0"},
        {"label": "Total Reach", "value": "0", "change": "+0%"},
    ]
    
    return metrics

@router.get("/best-times")
async def get_best_posting_times(current_user: User = Depends(get_current_active_user)):
    """
    Get optimal posting times data
    """
    # Mock heatmap data
    heatmap_data = [
        {"day": "Mon", "hours": [2, 3, 5, 8, 6, 4, 3, 5, 7, 9, 8, 6, 5, 7, 9, 8, 6, 4, 3, 2, 1, 1, 1, 1]},
        {"day": "Tue", "hours": [1, 2, 4, 7, 5, 3, 2, 4, 6, 8, 7, 5, 4, 6, 8, 7, 5, 3, 2, 1, 1, 1, 1, 1]},
        {"day": "Wed", "hours": [2, 3, 5, 8, 6, 4, 3, 5, 7, 9, 8, 6, 5, 7, 9, 8, 6, 4, 3, 2, 1, 1, 1, 1]},
        {"day": "Thu", "hours": [1, 2, 4, 7, 5, 3, 2, 4, 6, 8, 7, 5, 4, 6, 8, 7, 5, 3, 2, 1, 1, 1, 1, 1]},
        {"day": "Fri", "hours": [2, 3, 5, 8, 6, 4, 3, 5, 7, 9, 8, 6, 5, 7, 8, 7, 5, 3, 2, 1, 1, 1, 1, 1]},
        {"day": "Sat", "hours": [1, 1, 2, 3, 2, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 4, 3, 2, 2, 1, 1, 1, 1, 1]},
        {"day": "Sun", "hours": [1, 1, 1, 2, 2, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 4, 3, 2, 2, 1, 1, 1, 1, 1]},
    ]
    
    return heatmap_data
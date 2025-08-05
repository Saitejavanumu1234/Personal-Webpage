from fastapi import APIRouter, HTTPException, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase
from ..database import get_database
import logging

router = APIRouter(prefix="/stats", tags=["stats"])
logger = logging.getLogger(__name__)

@router.get("/")
async def get_site_stats(db: AsyncIOMotorDatabase = Depends(get_database)):
    """Get site statistics for hero section"""
    try:
        # In a real application, these would be calculated from actual data
        stats = {
            "happy_clients": 500,
            "projects_completed": 50000,
            "client_satisfaction": 99,
            "support_availability": "24/7",
            "uptime": 99.9,
            "countries_served": 45,
            "years_experience": 8,
            "team_members": 25
        }
        
        # You could also calculate real stats from the database:
        # newsletter_subscribers = await db.newsletter_subscribers.count_documents({"active": True})
        # contact_messages = await db.contact_messages.count_documents({})
        
        return {"stats": stats}
        
    except Exception as e:
        logger.error(f"Error fetching stats: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch statistics")

@router.get("/dashboard")
async def get_dashboard_stats(db: AsyncIOMotorDatabase = Depends(get_database)):
    """Get comprehensive dashboard statistics (admin endpoint)"""
    try:
        # Newsletter stats
        total_subscribers = await db.newsletter_subscribers.count_documents({})
        active_subscribers = await db.newsletter_subscribers.count_documents({"active": True})
        
        # Contact stats
        total_messages = await db.contact_messages.count_documents({})
        unread_messages = await db.contact_messages.count_documents({"status": "new"})
        
        dashboard_stats = {
            "newsletter": {
                "total_subscribers": total_subscribers,
                "active_subscribers": active_subscribers,
                "subscription_rate": round((active_subscribers / max(total_subscribers, 1)) * 100, 1)
            },
            "contact": {
                "total_messages": total_messages,
                "unread_messages": unread_messages,
                "response_rate": 95  # Mock data
            },
            "traffic": {
                "monthly_visitors": 25000,  # Mock data
                "bounce_rate": 35,
                "avg_session_duration": "3:45",
                "conversion_rate": 2.8
            },
            "performance": {
                "page_load_speed": "1.2s",
                "uptime": "99.9%",
                "server_response": "120ms"
            }
        }
        
        return dashboard_stats
        
    except Exception as e:
        logger.error(f"Error fetching dashboard stats: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch dashboard statistics")

@router.post("/update")
async def update_stats(
    stat_type: str,
    value: int,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Update specific statistic (admin endpoint)"""
    try:
        # This would typically update the stats in the database
        # For demo purposes, we'll just return success
        
        valid_stat_types = [
            "happy_clients", "projects_completed", 
            "client_satisfaction", "team_members"
        ]
        
        if stat_type not in valid_stat_types:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid stat type. Must be one of: {valid_stat_types}"
            )
        
        # In a real app, you'd update the database:
        # await db.site_stats.update_one(
        #     {"type": stat_type},
        #     {"$set": {"value": value, "updated_at": datetime.utcnow()}},
        #     upsert=True
        # )
        
        return {
            "success": True,
            "message": f"Successfully updated {stat_type} to {value}"
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating stats: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to update statistic")
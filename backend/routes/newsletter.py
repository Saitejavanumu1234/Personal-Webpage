from fastapi import APIRouter, HTTPException, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase
from ..models.newsletter import NewsletterSubscriber, NewsletterSubscribeRequest, NewsletterSubscribeResponse
from ..database import get_database
import logging

router = APIRouter(prefix="/newsletter", tags=["newsletter"])
logger = logging.getLogger(__name__)

@router.post("/subscribe", response_model=NewsletterSubscribeResponse)
async def subscribe_newsletter(
    request: NewsletterSubscribeRequest,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Subscribe to newsletter with email validation"""
    try:
        # Check if email already exists
        existing_subscriber = await db.newsletter_subscribers.find_one({"email": request.email})
        
        if existing_subscriber:
            if existing_subscriber.get("active", True):
                return NewsletterSubscribeResponse(
                    success=False,
                    message="Email is already subscribed to our newsletter"
                )
            else:
                # Reactivate inactive subscriber
                await db.newsletter_subscribers.update_one(
                    {"email": request.email},
                    {"$set": {"active": True}}
                )
                return NewsletterSubscribeResponse(
                    success=True,
                    message="Welcome back! Your subscription has been reactivated",
                    subscriber_id=existing_subscriber["id"]
                )
        
        # Create new subscriber
        subscriber = NewsletterSubscriber(email=request.email)
        await db.newsletter_subscribers.insert_one(subscriber.dict())
        
        logger.info(f"New newsletter subscription: {request.email}")
        
        return NewsletterSubscribeResponse(
            success=True,
            message="Successfully subscribed to our newsletter! Check your email for confirmation.",
            subscriber_id=subscriber.id
        )
        
    except Exception as e:
        logger.error(f"Newsletter subscription error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Failed to subscribe to newsletter. Please try again later."
        )

@router.get("/subscribers/count")
async def get_subscribers_count(db: AsyncIOMotorDatabase = Depends(get_database)):
    """Get total number of active subscribers"""
    try:
        count = await db.newsletter_subscribers.count_documents({"active": True})
        return {"count": count}
    except Exception as e:
        logger.error(f"Error getting subscriber count: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to get subscriber count")

@router.delete("/unsubscribe/{email}")
async def unsubscribe_newsletter(
    email: str,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Unsubscribe from newsletter"""
    try:
        result = await db.newsletter_subscribers.update_one(
            {"email": email},
            {"$set": {"active": False}}
        )
        
        if result.modified_count == 0:
            raise HTTPException(status_code=404, detail="Email not found in subscribers")
            
        return {"success": True, "message": "Successfully unsubscribed from newsletter"}
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Unsubscribe error: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to unsubscribe")
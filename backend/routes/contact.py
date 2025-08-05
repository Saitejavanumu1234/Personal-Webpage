from fastapi import APIRouter, HTTPException, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase
from models.contact import ContactMessage, ContactRequest, ContactResponse
from database import get_database
import logging

router = APIRouter(prefix="/contact", tags=["contact"])
logger = logging.getLogger(__name__)

@router.post("/", response_model=ContactResponse)
async def submit_contact_form(
    request: ContactRequest,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Submit contact form message"""
    try:
        # Create contact message
        contact_message = ContactMessage(
            name=request.name,
            email=request.email,
            subject=request.subject,
            message=request.message
        )
        
        # Insert into database
        await db.contact_messages.insert_one(contact_message.dict())
        
        logger.info(f"New contact message from: {request.email}")
        
        return ContactResponse(
            success=True,
            message="Thank you for your message! We'll get back to you within 24 hours.",
            ticket_id=contact_message.id
        )
        
    except Exception as e:
        logger.error(f"Contact form submission error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Failed to submit your message. Please try again later."
        )

@router.get("/messages")
async def get_contact_messages(
    db: AsyncIOMotorDatabase = Depends(get_database),
    status: str = None,
    limit: int = 50,
    skip: int = 0
):
    """Get contact messages (admin endpoint)"""
    try:
        filter_query = {}
        if status:
            filter_query["status"] = status
            
        messages = await db.contact_messages.find(filter_query, {"_id": 0})\
            .sort("created_at", -1)\
            .limit(limit)\
            .skip(skip)\
            .to_list(limit)
        
        total = await db.contact_messages.count_documents(filter_query)
        
        return {
            "messages": messages,
            "total": total,
            "limit": limit,
            "skip": skip
        }
        
    except Exception as e:
        logger.error(f"Error fetching contact messages: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch messages")

@router.patch("/messages/{message_id}/status")
async def update_message_status(
    message_id: str,
    status: str,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Update message status (admin endpoint)"""
    try:
        valid_statuses = ["new", "read", "replied"]
        if status not in valid_statuses:
            raise HTTPException(
                status_code=400, 
                detail=f"Invalid status. Must be one of: {valid_statuses}"
            )
        
        result = await db.contact_messages.update_one(
            {"id": message_id},
            {"$set": {"status": status}}
        )
        
        if result.modified_count == 0:
            raise HTTPException(status_code=404, detail="Message not found")
            
        return {"success": True, "message": "Message status updated successfully"}
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating message status: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to update message status")
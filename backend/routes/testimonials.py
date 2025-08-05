from fastapi import APIRouter, HTTPException, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase
from ..models.testimonial import Testimonial, TestimonialsResponse
from ..database import get_database
from datetime import datetime
import logging

router = APIRouter(prefix="/testimonials", tags=["testimonials"])
logger = logging.getLogger(__name__)

# Sample testimonials data
SAMPLE_TESTIMONIALS = [
    {
        "text": "Smooth has completely transformed our marketing strategy. The templates are not only beautiful but also incredibly effective at converting visitors into customers. Our conversion rate has increased by 300% since we started using their platform.",
        "author": "Sarah Johnson",
        "company": "TechStart Inc.",
        "avatar": "https://images.unsplash.com/photo-1494790108755-2616b612b526?w=100&h=100&fit=crop&crop=face",
        "rating": 5,
        "featured": True
    },
    {
        "text": "The level of customization and ease of use is unmatched. As a small business owner, I need tools that work right out of the box, and Smooth delivers exactly that. The support team is also incredibly responsive and helpful.",
        "author": "Marcus Chen",
        "company": "Digital Dynamics",
        "avatar": "https://images.unsplash.com/photo-1560250097-0b93528c311a?w=100&h=100&fit=crop&crop=face",
        "rating": 5,
        "featured": True
    },
    {
        "text": "I've tried many marketing platforms, but Smooth stands out for its professional design and powerful features. The analytics dashboard gives me exactly the insights I need to optimize my campaigns and improve ROI.",
        "author": "Elena Rodriguez",
        "company": "Creative Solutions",
        "avatar": "https://images.unsplash.com/photo-1494790108755-2616b612b526?w=100&h=100&fit=crop&crop=face",
        "rating": 5,
        "featured": True
    },
    {
        "text": "Outstanding platform with excellent customer service. The templates are modern, mobile-responsive, and load incredibly fast. Our website bounce rate has decreased significantly since switching to Smooth.",
        "author": "David Kim",
        "company": "Innovation Labs",
        "avatar": "https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=100&h=100&fit=crop&crop=face",
        "rating": 5,
        "featured": False
    },
    {
        "text": "Smooth made it possible for our team to create professional marketing materials without needing a designer. The drag-and-drop interface is intuitive, and the results speak for themselves.",
        "author": "Lisa Wong",
        "company": "Growth Partners",
        "avatar": "https://images.unsplash.com/photo-1494790108755-2616b612b526?w=100&h=100&fit=crop&crop=face",
        "rating": 5,
        "featured": False
    },
    {
        "text": "The ROI we've achieved using Smooth is remarkable. The platform has helped us streamline our marketing process and focus on what really matters - connecting with our customers and growing our business.",
        "author": "Alex Thompson",
        "company": "Future Ventures",
        "avatar": "https://images.unsplash.com/photo-1560250097-0b93528c311a?w=100&h=100&fit=crop&crop=face",
        "rating": 5,
        "featured": False
    }
]

@router.get("/", response_model=TestimonialsResponse)
async def get_testimonials(
    db: AsyncIOMotorDatabase = Depends(get_database),
    featured_only: bool = False,
    limit: int = None
):
    """Get testimonials with optional filtering"""
    try:
        testimonials_data = SAMPLE_TESTIMONIALS.copy()
        
        # Filter featured testimonials
        if featured_only:
            testimonials_data = [t for t in testimonials_data if t["featured"]]
        
        # Apply limit
        if limit:
            testimonials_data = testimonials_data[:limit]
        
        # Convert to Testimonial objects
        testimonials = []
        for testimonial_data in testimonials_data:
            testimonial = Testimonial(
                text=testimonial_data["text"],
                author=testimonial_data["author"],
                company=testimonial_data["company"],
                avatar=testimonial_data["avatar"],
                rating=testimonial_data["rating"],
                featured=testimonial_data["featured"],
                created_at=datetime.utcnow()  # Mock creation time
            )
            testimonials.append(testimonial)
        
        return TestimonialsResponse(testimonials=testimonials)
        
    except Exception as e:
        logger.error(f"Error fetching testimonials: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch testimonials")

@router.post("/", response_model=dict)
async def submit_testimonial(
    testimonial_data: dict,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Submit a new testimonial (requires approval)"""
    try:
        # Create testimonial object
        testimonial = Testimonial(
            text=testimonial_data["text"],
            author=testimonial_data["author"],
            company=testimonial_data["company"],
            avatar=testimonial_data.get("avatar", "https://via.placeholder.com/100x100"),
            rating=testimonial_data.get("rating", 5),
            approved=False  # Requires admin approval
        )
        
        # Insert into database
        await db.testimonials.insert_one(testimonial.dict())
        
        logger.info(f"New testimonial submitted by: {testimonial.author}")
        
        return {
            "success": True,
            "message": "Thank you for your testimonial! It will be reviewed and published soon.",
            "testimonial_id": testimonial.id
        }
        
    except Exception as e:
        logger.error(f"Error submitting testimonial: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to submit testimonial")

@router.get("/stats")
async def get_testimonial_stats(db: AsyncIOMotorDatabase = Depends(get_database)):
    """Get testimonial statistics"""
    try:
        total_testimonials = len(SAMPLE_TESTIMONIALS)
        average_rating = sum(t["rating"] for t in SAMPLE_TESTIMONIALS) / total_testimonials
        featured_count = len([t for t in SAMPLE_TESTIMONIALS if t["featured"]])
        
        return {
            "total_testimonials": total_testimonials,
            "average_rating": round(average_rating, 1),
            "featured_count": featured_count,
            "satisfaction_rate": "99%" # Based on high ratings
        }
        
    except Exception as e:
        logger.error(f"Error fetching testimonial stats: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch testimonial stats")
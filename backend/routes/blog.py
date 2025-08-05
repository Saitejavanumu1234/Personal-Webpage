from fastapi import APIRouter, HTTPException, Depends, Query
from motor.motor_asyncio import AsyncIOMotorDatabase
from ..models.blog import BlogPost, BlogPostsResponse, BlogAuthor
from ..database import get_database
from datetime import datetime
import logging

router = APIRouter(prefix="/blog", tags=["blog"])
logger = logging.getLogger(__name__)

# Sample blog posts data
SAMPLE_POSTS = [
    {
        "title": "Mastering Modern Marketing Automation",
        "slug": "mastering-modern-marketing-automation",
        "excerpt": "Discover the latest strategies and tools for automating your marketing processes and increasing conversion rates.",
        "content": "Marketing automation has revolutionized how businesses interact with their customers...",
        "image": "https://images.unsplash.com/39/lIZrwvbeRuuzqOoWJUEn_Photoaday_CSD%20%281%20of%201%29-5.jpg?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1Nzh8MHwxfHNlYXJjaHwyfHxidXNpbmVzc3xlbnwwfHx8fDE3NTQzODQ4NTB8MA&ixlib=rb-4.1.0&q=85",
        "author": {
            "name": "Sarah Johnson",
            "avatar": "https://images.unsplash.com/photo-1494790108755-2616b612b526?w=40&h=40&fit=crop&crop=face"
        },
        "published_at": "2024-01-15T10:00:00Z",
        "category": "Marketing",
        "tags": ["automation", "marketing", "conversion"],
        "comments_count": 23
    },
    {
        "title": "Building Responsive Landing Pages That Convert",
        "slug": "building-responsive-landing-pages-convert",
        "excerpt": "Learn the key principles of creating high-converting landing pages that work seamlessly across all devices.",
        "content": "A well-designed landing page can be the difference between success and failure...",
        "image": "https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1Nzh8MHwxfHNlYXJjaHwzfHxidXNpbmVzc3xlbnwwfHx8fDE3NTQzODQ4NTB8MA&ixlib=rb-4.1.0&q=85",
        "author": {
            "name": "Marcus Smith",
            "avatar": "https://images.unsplash.com/photo-1560250097-0b93528c311a?w=40&h=40&fit=crop&crop=face"
        },
        "published_at": "2024-01-12T14:30:00Z",
        "category": "Design",
        "tags": ["design", "conversion", "responsive"],
        "comments_count": 15
    },
    {
        "title": "The Future of Digital Marketing in 2024",
        "slug": "future-digital-marketing-2024",
        "excerpt": "Explore emerging trends and technologies that will shape digital marketing strategies in the coming year.",
        "content": "As we move forward into 2024, digital marketing continues to evolve...",
        "image": "https://images.unsplash.com/photo-1664575602276-acd073f104c1?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1Nzh8MHwxfHNlYXJjaHw0fHxidXNpbmVzc3xlbnwwfHx8fDE3NTQzODQ4NTB8MA&ixlib=rb-4.1.0&q=85",
        "author": {
            "name": "Elena Rodriguez",
            "avatar": "https://images.unsplash.com/photo-1494790108755-2616b612b526?w=40&h=40&fit=crop&crop=face"
        },
        "published_at": "2024-01-10T09:15:00Z",
        "category": "Trends",
        "tags": ["trends", "digital", "2024", "marketing"],
        "comments_count": 32
    },
    {
        "title": "Email Marketing Best Practices for Small Business",
        "slug": "email-marketing-best-practices-small-business",
        "excerpt": "Comprehensive guide to creating effective email campaigns that engage customers and drive sales for small businesses.",
        "content": "Email marketing remains one of the most effective digital marketing strategies...",
        "image": "https://images.unsplash.com/photo-1579403124614-197f69d8187b?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2NDF8MHwxfHNlYXJjaHwzfHxzb2Z0d2FyZXxlbnwwfHx8fDE3NTQzODQ4NTV8MA&ixlib=rb-4.1.0&q=85",
        "author": {
            "name": "David Chen",
            "avatar": "https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=40&h=40&fit=crop&crop=face"
        },
        "published_at": "2024-01-08T16:45:00Z",
        "category": "Email Marketing",
        "tags": ["email", "small business", "campaigns"],
        "comments_count": 18
    },
    {
        "title": "Social Media Analytics: Measuring What Matters",
        "slug": "social-media-analytics-measuring-matters",
        "excerpt": "Learn how to track and analyze social media metrics that actually impact your business goals and ROI.",
        "content": "In today's data-driven world, understanding social media analytics is crucial...",
        "image": "https://images.unsplash.com/photo-1461749280684-dccba630e2f6?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2NDF8MHwxfHNlYXJjaHw0fHxzb2Z0d2FyZXxlbnwwfHx8fDE3NTQzODQ4NTV8MA&ixlib=rb-4.1.0&q=85",
        "author": {
            "name": "Lisa Wong",
            "avatar": "https://images.unsplash.com/photo-1494790108755-2616b612b526?w=40&h=40&fit=crop&crop=face"
        },
        "published_at": "2024-01-05T11:20:00Z",
        "category": "Analytics",
        "tags": ["analytics", "social media", "ROI"],
        "comments_count": 27
    },
    {
        "title": "Content Marketing Strategy for SaaS Companies",
        "slug": "content-marketing-strategy-saas-companies",
        "excerpt": "Develop a comprehensive content marketing strategy tailored specifically for SaaS businesses to attract and retain customers.",
        "content": "SaaS companies face unique challenges when it comes to content marketing...",
        "image": "https://images.unsplash.com/photo-1556740758-90de374c12ad?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2NDF8MXwxfHNlYXJjaHwxfHxzb2Z0d2FyZXxlbnwwfHx8fDE3NTQzODQ4NTV8MA&ixlib=rb-4.1.0&q=85",
        "author": {
            "name": "Alex Thompson",
            "avatar": "https://images.unsplash.com/photo-1560250097-0b93528c311a?w=40&h=40&fit=crop&crop=face"
        },
        "published_at": "2024-01-03T13:10:00Z",
        "category": "Content Marketing",
        "tags": ["content", "saas", "strategy"],
        "comments_count": 21
    }
]

@router.get("/posts", response_model=BlogPostsResponse)
async def get_blog_posts(
    db: AsyncIOMotorDatabase = Depends(get_database),
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=50),
    category: str = None,
    tag: str = None
):
    """Get blog posts with pagination and filtering"""
    try:
        # For demo, we'll use sample data. In production, this would query the database
        posts_data = SAMPLE_POSTS.copy()
        
        # Filter by category
        if category:
            posts_data = [post for post in posts_data if post["category"].lower() == category.lower()]
            
        # Filter by tag
        if tag:
            posts_data = [post for post in posts_data if tag.lower() in [t.lower() for t in post["tags"]]]
        
        # Pagination
        total = len(posts_data)
        start_idx = (page - 1) * limit
        end_idx = start_idx + limit
        paginated_posts = posts_data[start_idx:end_idx]
        
        # Convert to BlogPost objects
        blog_posts = []
        for post_data in paginated_posts:
            # Parse datetime string
            published_at = datetime.fromisoformat(post_data["published_at"].replace('Z', '+00:00'))
            
            blog_post = BlogPost(
                title=post_data["title"],
                slug=post_data["slug"],
                excerpt=post_data["excerpt"],
                content=post_data["content"],
                image=post_data["image"],
                author=BlogAuthor(**post_data["author"]),
                published_at=published_at,
                category=post_data["category"],
                tags=post_data["tags"],
                comments_count=post_data["comments_count"]
            )
            blog_posts.append(blog_post)
        
        return BlogPostsResponse(
            posts=blog_posts,
            total=total,
            page=page,
            limit=limit
        )
        
    except Exception as e:
        logger.error(f"Error fetching blog posts: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch blog posts")

@router.get("/posts/{slug}")
async def get_blog_post_by_slug(
    slug: str,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Get single blog post by slug"""
    try:
        # Find post by slug
        post_data = next((post for post in SAMPLE_POSTS if post["slug"] == slug), None)
        
        if not post_data:
            raise HTTPException(status_code=404, detail="Blog post not found")
        
        # Parse datetime string
        published_at = datetime.fromisoformat(post_data["published_at"].replace('Z', '+00:00'))
        
        blog_post = BlogPost(
            title=post_data["title"],
            slug=post_data["slug"],
            excerpt=post_data["excerpt"],
            content=post_data["content"],
            image=post_data["image"],
            author=BlogAuthor(**post_data["author"]),
            published_at=published_at,
            category=post_data["category"],
            tags=post_data["tags"],
            comments_count=post_data["comments_count"]
        )
        
        return blog_post
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error fetching blog post: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch blog post")

@router.get("/categories")
async def get_blog_categories(db: AsyncIOMotorDatabase = Depends(get_database)):
    """Get all blog categories"""
    try:
        categories = list(set(post["category"] for post in SAMPLE_POSTS))
        return {"categories": categories}
        
    except Exception as e:
        logger.error(f"Error fetching categories: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch categories")

@router.get("/tags")
async def get_blog_tags(db: AsyncIOMotorDatabase = Depends(get_database)):
    """Get all blog tags"""
    try:
        all_tags = []
        for post in SAMPLE_POSTS:
            all_tags.extend(post["tags"])
        unique_tags = list(set(all_tags))
        return {"tags": unique_tags}
        
    except Exception as e:
        logger.error(f"Error fetching tags: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch tags")
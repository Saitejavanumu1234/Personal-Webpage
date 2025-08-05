# Smooth Landing Page - Backend Integration Contracts

## API Endpoints Overview

### Base URL: `/api`

## 1. Newsletter Subscription
**Endpoint:** `POST /api/newsletter/subscribe`

**Request Body:**
```json
{
  "email": "user@example.com"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Successfully subscribed to newsletter",
  "subscriber_id": "uuid"
}
```

**Mock Data Integration:**
- Replace Newsletter.jsx mock subscription with actual API call
- Store email addresses in MongoDB
- Send confirmation emails (mocked)

## 2. Contact Form
**Endpoint:** `POST /api/contact`

**Request Body:**
```json
{
  "name": "John Doe",
  "email": "john@example.com", 
  "subject": "Inquiry",
  "message": "Hello, I'm interested in your services"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Message sent successfully",
  "ticket_id": "uuid"
}
```

## 3. Blog Posts
**Endpoint:** `GET /api/blog/posts`

**Response:**
```json
{
  "posts": [
    {
      "id": "uuid",
      "title": "Blog Post Title",
      "excerpt": "Short description...",
      "content": "Full blog content...",
      "image": "image_url",
      "author": {
        "name": "Author Name",
        "avatar": "avatar_url"
      },
      "date": "2024-01-01",
      "category": "News & Article",
      "comments_count": 23,
      "tags": ["marketing", "business"]
    }
  ]
}
```

**Mock Data Integration:**
- Replace blogPosts in mockData.js with API data
- Add dynamic loading states
- Implement pagination

## 4. Testimonials
**Endpoint:** `GET /api/testimonials`

**Response:**
```json
{
  "testimonials": [
    {
      "id": "uuid",
      "text": "Testimonial content...",
      "author": "Client Name",
      "company": "Company Name",
      "avatar": "avatar_url",
      "rating": 5,
      "featured": true
    }
  ]
}
```

**Mock Data Integration:**
- Replace testimonialsData with API data
- Add admin interface to manage testimonials

## 5. Client Logos
**Endpoint:** `GET /api/clients`

**Response:**
```json
{
  "clients": [
    {
      "id": "uuid",
      "name": "Client Company",
      "logo": "logo_url",
      "website": "https://client.com",
      "active": true
    }
  ]
}
```

## 6. Statistics/Counters
**Endpoint:** `GET /api/stats`

**Response:**
```json
{
  "stats": {
    "happy_clients": 500,
    "projects_completed": 50000,
    "client_satisfaction": 99,
    "support_availability": "24/7"
  }
}
```

## 7. Email Templates & Notifications
**Endpoint:** `POST /api/email/send`

**Request Body:**
```json
{
  "type": "newsletter_welcome|contact_confirmation",
  "recipient": "user@example.com",
  "data": {...}
}
```

## Database Schema

### Collections:

1. **newsletter_subscribers**
   - _id: ObjectId
   - email: String (unique)
   - subscribed_at: Date
   - confirmed: Boolean
   - active: Boolean

2. **contact_messages**
   - _id: ObjectId
   - name: String
   - email: String
   - subject: String
   - message: String
   - status: String (new, read, replied)
   - created_at: Date

3. **blog_posts**
   - _id: ObjectId
   - title: String
   - slug: String (unique)
   - excerpt: String
   - content: String
   - image: String
   - author: Object
   - published_at: Date
   - category: String
   - tags: Array
   - comments_count: Number
   - status: String (draft, published)

4. **testimonials**
   - _id: ObjectId
   - text: String
   - author: String
   - company: String
   - avatar: String
   - rating: Number
   - featured: Boolean
   - approved: Boolean
   - created_at: Date

5. **clients**
   - _id: ObjectId
   - name: String
   - logo: String
   - website: String
   - active: Boolean
   - order: Number

6. **site_stats**
   - _id: ObjectId
   - type: String (clients, projects, satisfaction, support)
   - value: Mixed
   - updated_at: Date

## Frontend Integration Plan

### Files to Update:
1. **Newsletter.jsx** - Replace mock with `/api/newsletter/subscribe`
2. **Blog.jsx** - Replace mockData with `/api/blog/posts`  
3. **Testimonials.jsx** - Replace mockData with `/api/testimonials`
4. **Clients.jsx** - Replace mockData with `/api/clients`
5. **Hero.jsx** - Replace mock stats with `/api/stats`

### New Components:
1. **ContactModal.jsx** - Contact form modal component
2. **LoadingSpinner.jsx** - Loading states for API calls

### Error Handling:
- Network error handling with toast notifications
- Loading states for all API calls
- Retry logic for failed requests
- Graceful fallbacks to mock data if APIs fail

## Implementation Order:
1. ✅ Create database models and basic CRUD endpoints
2. ✅ Newsletter subscription with email validation
3. ✅ Contact form with message storage
4. ✅ Blog posts management
5. ✅ Testimonials and client logos
6. ✅ Statistics dashboard
7. ✅ Frontend integration with loading states
8. ✅ Error handling and user feedback
9. ✅ Email notifications (mocked)

## Testing Requirements:
- Form validation testing
- Email format validation
- API response handling
- Loading states
- Error scenarios
- Dark mode compatibility
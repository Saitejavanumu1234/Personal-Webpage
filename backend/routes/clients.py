from fastapi import APIRouter, HTTPException, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase
from ..models.client import Client, ClientsResponse
from ..database import get_database
import logging

router = APIRouter(prefix="/clients", tags=["clients"])
logger = logging.getLogger(__name__)

# Sample client data
SAMPLE_CLIENTS = [
    {
        "name": "TechCorp Solutions",
        "logo": "https://via.placeholder.com/120x60/4F46E5/ffffff?text=TechCorp",
        "website": "https://techcorp.example.com",
        "order": 1
    },
    {
        "name": "Digital Innovations",
        "logo": "https://via.placeholder.com/120x60/06B6D4/ffffff?text=Digital+Innovations",
        "website": "https://digitalinnovations.example.com",
        "order": 2
    },
    {
        "name": "Growth Partners",
        "logo": "https://via.placeholder.com/120x60/10B981/ffffff?text=Growth+Partners",
        "website": "https://growthpartners.example.com",
        "order": 3
    },
    {
        "name": "Creative Studios",
        "logo": "https://via.placeholder.com/120x60/F59E0B/ffffff?text=Creative+Studios",
        "website": "https://creativestudios.example.com",
        "order": 4
    },
    {
        "name": "Future Ventures",
        "logo": "https://via.placeholder.com/120x60/EF4444/ffffff?text=Future+Ventures",
        "website": "https://futureventures.example.com",
        "order": 5
    },
    {
        "name": "Innovation Labs",
        "logo": "https://via.placeholder.com/120x60/8B5CF6/ffffff?text=Innovation+Labs",
        "website": "https://innovationlabs.example.com",
        "order": 6
    },
    {
        "name": "Smart Solutions",
        "logo": "https://via.placeholder.com/120x60/F97316/ffffff?text=Smart+Solutions",
        "website": "https://smartsolutions.example.com",
        "order": 7
    },
    {
        "name": "Next Gen Tech",
        "logo": "https://via.placeholder.com/120x60/84CC16/ffffff?text=Next+Gen",
        "website": "https://nextgentech.example.com",
        "order": 8
    }
]

@router.get("/", response_model=ClientsResponse)
async def get_clients(
    db: AsyncIOMotorDatabase = Depends(get_database),
    active_only: bool = True
):
    """Get client logos"""
    try:
        clients_data = SAMPLE_CLIENTS.copy()
        
        # Filter active clients
        if active_only:
            clients_data = [c for c in clients_data if c.get("active", True)]
        
        # Sort by order
        clients_data.sort(key=lambda x: x["order"])
        
        # Convert to Client objects
        clients = []
        for client_data in clients_data:
            client = Client(
                name=client_data["name"],
                logo=client_data["logo"],
                website=client_data.get("website"),
                order=client_data["order"]
            )
            clients.append(client)
        
        return ClientsResponse(clients=clients)
        
    except Exception as e:
        logger.error(f"Error fetching clients: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch clients")

@router.post("/", response_model=dict)
async def add_client(
    client_data: dict,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Add new client (admin endpoint)"""
    try:
        client = Client(
            name=client_data["name"],
            logo=client_data["logo"],
            website=client_data.get("website"),
            order=client_data.get("order", 999)
        )
        
        # Insert into database
        await db.clients.insert_one(client.dict())
        
        logger.info(f"New client added: {client.name}")
        
        return {
            "success": True,
            "message": "Client added successfully",
            "client_id": client.id
        }
        
    except Exception as e:
        logger.error(f"Error adding client: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to add client")

@router.delete("/{client_id}")
async def delete_client(
    client_id: str,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Delete client (admin endpoint)"""
    try:
        result = await db.clients.delete_one({"id": client_id})
        
        if result.deleted_count == 0:
            raise HTTPException(status_code=404, detail="Client not found")
            
        return {"success": True, "message": "Client deleted successfully"}
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting client: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to delete client")
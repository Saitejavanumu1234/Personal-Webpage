from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
import os

# MongoDB connection - using existing client from server.py
def get_database() -> AsyncIOMotorDatabase:
    """Get database instance"""
    from server import db
    return db
from fastapi import FastAPI, APIRouter, HTTPException
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from models import ContactRequest, ContactRequestCreate, ContactResponse
from email_service import email_service

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Add your routes to the router instead of directly to app
@api_router.get("/")
async def root():
    return {"message": "Hello World"}

@api_router.post("/contact", response_model=ContactResponse)
async def create_contact_request(contact_data: ContactRequestCreate):
    """
    Handle contact form submission:
    1. Save to MongoDB
    2. Send email via Google SMTP
    """
    try:
        # Create contact request object
        contact_request = ContactRequest(**contact_data.dict())
        
        # Save to MongoDB
        logger.info(f"Saving contact request from {contact_data.email} to database")
        await db.contact_requests.insert_one(contact_request.dict())
        
        # Send email
        logger.info(f"Attempting to send email for contact request {contact_request.id}")
        email_sent = email_service.send_contact_email(
            name=contact_data.name,
            email=contact_data.email,
            subject=contact_data.subject,
            message=contact_data.message
        )
        
        if email_sent:
            # Update status to sent
            await db.contact_requests.update_one(
                {"id": contact_request.id},
                {"$set": {"status": "sent"}}
            )
            logger.info(f"Contact request {contact_request.id} processed successfully")
            return ContactResponse(
                success=True,
                message="Thank you! Your message has been sent successfully.",
                id=contact_request.id
            )
        else:
            # Update status to failed
            await db.contact_requests.update_one(
                {"id": contact_request.id},
                {"$set": {"status": "failed"}}
            )
            logger.error(f"Failed to send email for contact request {contact_request.id}")
            raise HTTPException(
                status_code=500,
                detail="Failed to send email. Please try again later."
            )
            
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error processing contact request: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="An error occurred while processing your request."
        )

@api_router.get("/contact-requests")
async def get_contact_requests():
    """
    Get all contact requests (for admin purposes)
    """
    try:
        # Exclude MongoDB's _id field to avoid ObjectId serialization issues
        requests = await db.contact_requests.find({}, {"_id": 0}).sort("created_at", -1).to_list(100)
        return {"success": True, "requests": requests}
    except Exception as e:
        logger.error(f"Error fetching contact requests: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
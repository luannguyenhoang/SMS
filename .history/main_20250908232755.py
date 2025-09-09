"""
SMS Application - Main Entry Point
A modern Python web application for SMS management
"""

import uvicorn
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import List, Optional
import os
from pathlib import Path

# Initialize FastAPI app
app = FastAPI(
    title="SMS Management System",
    description="A modern SMS management platform",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class SMSMessage(BaseModel):
    id: Optional[int] = None
    phone_number: str
    message: str
    status: str = "pending"
    created_at: Optional[str] = None

class SMSResponse(BaseModel):
    success: bool
    message: str
    data: Optional[dict] = None

# In-memory storage (replace with database in production)
sms_messages = []
message_counter = 0

@app.get("/", response_class=HTMLResponse)
async def read_root():
    """Serve the home page"""
    html_file = Path("home.html")
    if html_file.exists():
        with open(html_file, "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())
    return HTMLResponse(content="<h1>SMS Management System</h1><p>Welcome to SMS API</p>")

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "message": "SMS API is running"}

@app.get("/api/sms", response_model=List[SMSMessage])
async def get_sms_messages():
    """Get all SMS messages"""
    return sms_messages

@app.post("/api/sms", response_model=SMSResponse)
async def create_sms_message(sms: SMSMessage):
    """Create a new SMS message"""
    global message_counter
    message_counter += 1
    
    sms.id = message_counter
    sms.status = "pending"
    sms.created_at = "2024-01-01T00:00:00Z"  # In production, use datetime.now()
    
    sms_messages.append(sms)
    
    return SMSResponse(
        success=True,
        message="SMS message created successfully",
        data=sms.dict()
    )

@app.get("/api/sms/{sms_id}", response_model=SMSMessage)
async def get_sms_message(sms_id: int):
    """Get a specific SMS message by ID"""
    for sms in sms_messages:
        if sms.id == sms_id:
            return sms
    raise HTTPException(status_code=404, detail="SMS message not found")

@app.put("/api/sms/{sms_id}", response_model=SMSResponse)
async def update_sms_message(sms_id: int, sms_update: SMSMessage):
    """Update an SMS message"""
    for i, sms in enumerate(sms_messages):
        if sms.id == sms_id:
            sms_messages[i] = sms_update
            sms_messages[i].id = sms_id
            return SMSResponse(
                success=True,
                message="SMS message updated successfully",
                data=sms_messages[i].dict()
            )
    raise HTTPException(status_code=404, detail="SMS message not found")

@app.delete("/api/sms/{sms_id}", response_model=SMSResponse)
async def delete_sms_message(sms_id: int):
    """Delete an SMS message"""
    global sms_messages
    sms_messages = [sms for sms in sms_messages if sms.id != sms_id]
    return SMSResponse(
        success=True,
        message="SMS message deleted successfully"
    )

@app.get("/api/stats")
async def get_stats():
    """Get SMS statistics"""
    total_messages = len(sms_messages)
    pending_messages = len([sms for sms in sms_messages if sms.status == "pending"])
    sent_messages = len([sms for sms in sms_messages if sms.status == "sent"])
    failed_messages = len([sms for sms in sms_messages if sms.status == "failed"])
    
    return {
        "total_messages": total_messages,
        "pending_messages": pending_messages,
        "sent_messages": sent_messages,
        "failed_messages": failed_messages
    }

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )

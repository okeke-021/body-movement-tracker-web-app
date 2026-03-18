import os
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from typing import List, Dict, Any
import uvicorn
import redis.asyncio as redis
from redis.asyncio.client import Redis
import json
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Redis connection
redis_client: Redis = None

# WebSocket connections
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            try:
                await connection.send_text(message)
            except WebSocketDisconnect:
                self.disconnect(connection)

manager = ConnectionManager()

# Initialize Redis connection
async def init_redis():
    global redis_client
    redis_client = redis.Redis(
        host=os.getenv("REDIS_HOST", "localhost"),
        port=int(os.getenv("REDIS_PORT", 6379)),
        db=0,
        decode_responses=True
    )
    try:
        await redis_client.ping()
        logger.info("Connected to Redis")
    except Exception as e:
        logger.error(f"Failed to connect to Redis: {e}")
        raise

# Startup event
@app.on_event("startup")
async def startup_event():
    await init_redis()

# WebSocket endpoint for movement tracking
@app.websocket("/ws/movement")
async def websocket_movement(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            movement_data = json.loads(data)

            # Store movement data in Redis
            if redis_client:
                timestamp = datetime.now().isoformat()
                movement_data["timestamp"] = timestamp
                await redis_client.rpush("movement_data", json.dumps(movement_data))

            # Broadcast to all connected clients
            await manager.broadcast(json.dumps(movement_data))
    except WebSocketDisconnect:
        manager.disconnect(websocket)
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
        manager.disconnect(websocket)

# API endpoint to get movement history
@app.get("/api/movement/history")
async def get_movement_history(limit: int = 100):
    if not redis_client:
        return {"error": "Redis not connected"}

    try:
        movement_data = await redis_client.lrange("movement_data", -limit, -1)
        return {"data": [json.loads(item) for item in movement_data]}
    except Exception as e:
        logger.error(f"Error fetching movement history: {e}")
        return {"error": str(e)}

# Serve static files
app.mount("/", StaticFiles(directory="static", html=True), name="static")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
import asyncio
import json
from typing import Optional

import websockets


class WebSocketClient:
    def __init__(self, uri: str):
        self.uri = uri
        self.connection: Optional[websockets.WebSocketClientProtocol] = None

    async def connect(self):
        self.connection = await websockets.connect(self.uri)
        print(f"Connected to {self.uri}")

    async def send(self, message: str):
        if self.connection:
            await self.connection.send(message)
            print(f"Sent: {message}")

    async def send_json(self, data: dict):
        await self.send(json.dumps(data))

    async def recv(self) -> str:
        if self.connection:
            return await self.connection.recv()
        return ""

    async def close(self):
        if self.connection:
            await self.connection.close()
            print("Connection closed")

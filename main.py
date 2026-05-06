import asyncio
from os import getenv

from dotenv import load_dotenv

from src import Joystick, WebSocketClient

load_dotenv()


async def main():
    ws = WebSocketClient(getenv("WS_URI"))
    joystick = Joystick()

    await ws.connect()

    while True:
        try:
            actions = joystick.run()
            await ws.send_json(actions)

            response = await ws.recv()
            print(response)
        except asyncio.exceptions.CancelledError:
            break

    await ws.close()


if __name__ == "__main__":
    asyncio.run(main())

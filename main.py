import asyncio
import os

from dotenv import load_dotenv

load_dotenv()


async def main():
    print("Hello from mcp-crash-course!")
    print(os.environ.get(""))


if __name__ == "__main__":
    asyncio.run(main())

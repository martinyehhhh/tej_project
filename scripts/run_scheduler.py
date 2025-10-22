import asyncio

from app.main import create_app


async def main() -> None:
    app = create_app()
    await asyncio.Event().wait()


if __name__ == "__main__":
    asyncio.run(main())

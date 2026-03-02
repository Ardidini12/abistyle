import pytest
from httpx import ASGITransport, AsyncClient
from app.core.db import connect_db, close_db, get_database
from app.main import app

@pytest.mark.asyncio
async def test_db():
 async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
  response = await ac.get
  await connect_db()
  await get_database()
  await close_db()

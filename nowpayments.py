import aiohttp
from config import NOWPAYMENTS_API_KEY

async def create_payment(amount: float = 29.0, description: str = "Premium Access"):
    async with aiohttp.ClientSession() as session:
        headers = {"x-api-key": NOWPAYMENTS_API_KEY}
        data = {
            "price_amount": amount,
            "price_currency": "USD",
            "pay_currency": "USDT",
            "order_description": description,
        }
        async with session.post("https://api.nowpayments.io/v1/payment", json=data, headers=headers) as resp:
            return await resp.json()

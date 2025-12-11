import json
from channels.generic.websocket import AsyncWebsocketConsumer

class MarketConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        # 1. Get the symbol from the URL (e.g., 'BTCUSDT')
        self.symbol = self.scope['url_route']['kwargs']['symbol']
        self.room_group_name = f'market_{self.symbol}'

        # 2. Join the "Room" for this symbol
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        
        await self.accept()

    async def disconnect(self, close_code):
        # Leave the room
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    # 4. Receive data from Redis and send it to the User
    async def price_update(self, event):
        price_data = event['data']
        await self.send(text_data=json.dumps(price_data))
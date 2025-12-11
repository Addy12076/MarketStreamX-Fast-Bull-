from channels.generic.websocket import AsyncWebsocketConsumer
from googletrans import Translator
import json

translator = Translator()

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room = "global_lobby"
        await self.channel_layer.group_add(self.room, self.channel_name)
        await self.accept()

    async def receive(self, text_data):
        data = json.loads(text_data)
        msg = data['message']
        
        
        try:
            translated = translator.translate(msg, dest='en').text
        except:
            translated = msg

        await self.channel_layer.group_send(
            self.room,
            {
                'type': 'chat_message',
                'original': msg,
                'translated': translated,
                'sender': data['username']
            }
        )

    async def chat_message(self, event):
        await self.send(text_data=json.dumps(event))
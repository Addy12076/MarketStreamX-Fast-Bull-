from celery import shared_task
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
import random
import time

@shared_task
def broadcast_market_data():
    layer = get_channel_layer()
    symbols = ['BTCUSDT', 'ETHUSDT', 'EURUSD']
    
    # Simulate fetching data
    for sym in symbols:
        price = round(random.uniform(90000, 99000), 2)
        payload = {
            'symbol': sym,
            'price': price,
            'timestamp': time.time()
        }
        
        
        async_to_sync(layer.group_send)(
            f'market_{sym}',
            {
                'type': 'price_update',
                'data': payload
            }
        )
    return "Prices Pushed"
from django.db import models
from django.conf import settings

class Order(models.Model):
    ORDER_TYPES = (('BUY', 'Buy'), ('SELL', 'Sell'))
    STATUS_CHOICES = (('PENDING', 'Pending'), ('FILLED', 'Filled'), ('CLOSED', 'Closed'))

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    symbol = models.CharField(max_length=20) # e.g., BTCUSDT
    side = models.CharField(max_length=4, choices=ORDER_TYPES)
    quantity = models.DecimalField(max_digits=20, decimal_places=8)
    
    # Prices
    open_price = models.DecimalField(max_digits=20, decimal_places=8)
    close_price = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)
    
    # Profit/Loss 
    pnl = models.DecimalField(max_digits=20, decimal_places=2, default=0.00)
    
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)
    closed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} | {self.side} {self.symbol} | PnL: ${self.pnl}"
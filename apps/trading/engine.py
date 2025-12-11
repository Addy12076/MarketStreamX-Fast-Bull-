from decimal import Decimal
from django.utils import timezone
from apps.core.models import User
from .models import Order

class TradingEngine:
    
    @staticmethod
    def execute_market_order(user_id, symbol, side, quantity, current_price):
        """
        Executes a market order (Buy/Sell) instantly.
        """
        user = User.objects.get(id=user_id)
        cost = Decimal(quantity) * Decimal(current_price)

        # 1. RISK CHECK: Does user have enough money?
        if side == 'BUY':
            if user.balance < cost:
                return {"error": "Insufficient Balance"}
            
            # Deduct balance immediately (Margin)
            user.balance -= cost
            user.save()

        # 2. CREATE ORDER IN DB
        order = Order.objects.create(
            user=user,
            symbol=symbol,
            side=side,
            quantity=quantity,
            open_price=current_price,
            status='FILLED'
        )

        return {"success": True, "order_id": order.id, "new_balance": user.balance}

    @staticmethod
    def close_position(order_id, current_price):
        """
        Closes a trade and calculates Profit/Loss.
        """
        order = Order.objects.get(id=order_id)
        
        if order.status == 'CLOSED':
            return {"error": "Order already closed"}

        
        diff = Decimal(current_price) - order.open_price
        if order.side == 'SELL':
            diff = order.open_price - Decimal(current_price)
            
        profit = diff * order.quantity

    
        margin_used = order.quantity * order.open_price
        order.user.balance += (margin_used + profit)
        order.user.save()

        
        order.close_price = current_price
        order.pnl = profit
        order.status = 'CLOSED'
        order.closed_at = timezone.now()
        order.save()

        return {"success": True, "pnl": profit, "new_balance": order.user.balance}
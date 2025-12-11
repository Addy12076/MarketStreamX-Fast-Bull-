from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .serializers import TradeSerializer
from .engine import TradingEngine

class PlaceOrderView(APIView):
    permission_classes = [IsAuthenticated] 

    def post(self, request):
        serializer = TradeSerializer(data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data
            
            result = TradingEngine.execute_market_order(
                user_id=request.user.id, 
                symbol=data['symbol'],
                side=data['side'],
                quantity=data['quantity'],
                current_price=data['price']
            )

            if "error" in result:
                return Response(result, status=400)
            
            return Response(result, status=200)
        
        return Response(serializer.errors, status=400)
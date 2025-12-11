from rest_framework import serializers

class TradeSerializer(serializers.Serializer):
    symbol = serializers.CharField(max_length=10) # e.g., "BTCUSDT"
    side = serializers.ChoiceField(choices=["BUY", "SELL"])
    quantity = serializers.DecimalField(max_digits=20, decimal_places=8)
    price = serializers.DecimalField(max_digits=20, decimal_places=8) 
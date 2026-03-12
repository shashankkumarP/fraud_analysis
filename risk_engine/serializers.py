from rest_framework import serializers

class TransactionSerializer(serializers.Serializer):
    features = serializers.ListField(
        child=serializers.FloatField()
    )
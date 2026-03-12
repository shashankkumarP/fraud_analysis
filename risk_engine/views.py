from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import TransactionSerializer
from services.risk_scoring import predict_fraud

@api_view(['POST'])
def score_transaction(request):
    serializer = TransactionSerializer(data=request.data)
    if serializer.is_valid():
        features = serializer.validated_data['features']
        try:
            probability, risk = predict_fraud(features)
        except ValueError as e:
            return Response({'error': str(e)}, status=400)
            
        return Response({
            'fraud_probability': probability,
            'risk_classification': risk
        })
    else:
        return Response(serializer.errors, status=400)
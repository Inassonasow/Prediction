from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .serializers import BudgetPredictionSerializer
from .api import predire_budget
from .models import PredictionHistorique

def prediction_view(request):
    return render(request, 'app_recette/prediction.html')

class BudgetPredictionViewSet(viewsets.ViewSet):
    # Cette méthode sera appelée pour POST /api/predictions/predict/
    @action(detail=False, methods=['post'], url_path='predict')
    def predict_budget(self, request):
        serializer = BudgetPredictionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        commune = serializer.validated_data['commune']
        annee = serializer.validated_data['annee']
        prediction = predire_budget(commune, annee)

        if "error" in prediction:
            return Response(prediction, status=status.HTTP_400_BAD_REQUEST)

        PredictionHistorique.objects.create(
            commune=commune,
            annee=annee,
            recettes_predites=prediction['recettes'],
            depenses_predites=prediction['depenses']
        )

        return Response({
            "commune": commune,
            "annee": annee,
            "recettes": prediction['recettes'],
            "depenses": prediction['depenses']
        })
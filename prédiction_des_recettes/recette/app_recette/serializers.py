from rest_framework import serializers

class BudgetPredictionSerializer(serializers.Serializer):
    commune = serializers.CharField()
    annee = serializers.IntegerField(min_value=2026, max_value=2100)

from django.db import models

# Create your models here.

class PredictionHistorique(models.Model):
    commune = models.CharField(max_length=100)
    annee = models.IntegerField()
    recettes_predites = models.FloatField()
    depenses_predites = models.FloatField()
    date_prediction = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date_prediction']

    def __str__(self):
        return f"{self.commune} - {self.annee}"

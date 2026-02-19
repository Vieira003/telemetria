from django.db import models

class Vehicle(models.Model):
    name = models.CharField(max_length=100)
    plate = models.CharField(max_length=20, unique=True)
    # Adicione outros campos se necessário, como modelo, ano, etc.

    def __str__(self):
        return f"{self.name} - {self.plate}"

class Measurement(models.Model):
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE)
    timestamp = models.DateTimeField(auto_now_add=True)
    temperature = models.FloatField()  # Temperatura em graus Celsius
    fuel_level = models.FloatField()  # Nível de combustível em porcentagem
    km_traveled = models.FloatField()  # Quilômetros percorridos

    def __str__(self):
        return f"Medição de {self.vehicle.name} em {self.timestamp}"

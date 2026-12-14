from decimal import Decimal
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Alumno(models.Model):
    rut = models.CharField(unique=True,null=False,max_length=12)
    nombres = models.CharField(null=False,max_length=100)
    apellidos = models.CharField(null=False,max_length=100)
    email = models.CharField(null=False,max_length=100)
    carrera = models.CharField(null=False,max_length=100)

    class Meta:
        verbose_name_plural = "Alumnos"
        ordering = ["nombres"]

    def __str__(self):
        return self.nombres
# Create your models here.
class AsignaturaSemestre(models.Model):
    codigo = models.CharField(null=False,max_length=10)
    nombre = models.CharField(null=False,max_length=100)
    semestre = models.CharField(null=False,max_length=6)
    nota_final = models.DecimalField(null=False, max_digits=2,decimal_places=1,validators=
                                     [MinValueValidator(Decimal('4.0')),
                                      MaxValueValidator(Decimal('7.0'))])
    Alumno_Id = models.ForeignKey(Alumno,on_delete=models.CASCADE)

    class Meta:
        verbose_name_plural = "AsignaturasSemestre"
        ordering = ["nombre"]

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"
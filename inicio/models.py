from contextlib import nullcontext
from django.db import models
from datetime import date

# Create your models here.
#ejemplos
#nombredelcampo = models.TextField()
#nombredelcampo = models.IntegerField(default=0)
#nombredelcampo = models.BooleanField(default=False)

class Paises(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateField(default=date.today)
    updated_at = models.DateField(null=True, blank=True)
    def __str__(self):
        return self.name

class Departamentos(models.Model):
    id_pais = models.ForeignKey(Paises, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='imagenes')
    created_at = models.DateField(default=date.today)
    updated_at = models.DateField(null=True, blank=True)
    def __str__(self):
        return self.name

class Municipios(models.Model):
    id_pais = models.ForeignKey(Paises, on_delete=models.CASCADE)
    id_departamento = models.ForeignKey(Departamentos, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    created_at = models.DateField(default=date.today)
    updated_at = models.DateField(null=True, blank=True)
    def __str__(self):
        return self.name

class Comunas(models.Model):
    id_departamento = models.ForeignKey(Departamentos, on_delete=models.CASCADE)
    id_municipio = models.ForeignKey(Municipios, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    created_at = models.DateField(default=date.today)
    updated_at = models.DateField(null=True, blank=True)
    def __str__(self):
        return self.name

class Barrios(models.Model):
    id_departamento = models.ForeignKey(Departamentos, on_delete=models.CASCADE)
    id_municipio = models.ForeignKey(Municipios, on_delete=models.CASCADE)
    id_comuna = models.ForeignKey(Comunas, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    created_at = models.DateField(default=date.today)
    updated_at = models.DateField(null=True, blank=True)
    def __str__(self):
        return self.name

class Fuentes_llegada(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateField(default=date.today)
    updated_at = models.DateField(null=True, blank=True)
    def __str__(self):
        return self.name

class Grupo_trabajo(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateField(default=date.today)
    updated_at = models.DateField(null=True, blank=True)
    def __str__(self):
        return self.name

class Estado_civil(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateField(default=date.today)
    updated_at = models.DateField(null=True, blank=True)
    def __str__(self):
        return self.name


class Nivel_educativo(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateField(default=date.today)
    updated_at = models.DateField(null=True, blank=True)
    def __str__(self):
        return self.name

class Parentescos(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateField(default=date.today)
    updated_at = models.DateField(null=True, blank=True)
    def __str__(self):
        return self.name

class Situacion_laboral(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateField(default=date.today)
    updated_at = models.DateField(null=True, blank=True)
    def __str__(self):
        return self.name

class Tipo_asociado(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateField(default=date.today)
    updated_at = models.DateField(null=True, blank=True)
    def __str__(self):
        return self.name

class Titulos_formacion(models.Model):
    id_nivel_educativo = models.ForeignKey(Nivel_educativo, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    created_at = models.DateField(default=date.today)
    updated_at = models.DateField(null=True, blank=True)
    def __str__(self):
        return self.name


from django.db import models
from django.utils.text import slugify

# Create your models here.

class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    categoria = models.CharField(max_length=100, null=True, blank=True)
    marca = models.CharField(max_length=100, blank=True, null=True)
    imagenPrincipal = models.ImageField(upload_to='productos/')
    imagenSecundaria1 = models.ImageField(upload_to='productos/', blank=True, null=True)
    imagenSecundaria2 = models.ImageField(upload_to='productos/', blank=True, null=True)
    descripcion = models.TextField(blank=True, null=True)
    ficha_tecnica = models.FileField(upload_to='fichas/', blank=True, null=True)
    sub_arriendo = models.BooleanField(default=False)

    def __str__(self):
        return self.nombre

    def obtener_caracteristicas(self):
        return self.caracteristicas.split('\n') if self.caracteristicas else []

    # ↓ para el tab Descripción limpio (si lo estabas usando)
    def descripcion_pura(self):
        if not self.descripcion:
            return ""
        car_set = set(s.strip() for s in self.obtener_caracteristicas() if s.strip())
        desc_lines = [l for l in self.descripcion.replace('\r\n', '\n').split('\n')]
        filtradas = [l for l in desc_lines if l.strip() and l.strip() not in car_set]
        return '\n'.join(filtradas)

class Especificacion(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='especificaciones')
    atributo = models.CharField(max_length=120)
    valor = models.CharField(max_length=255)
    orden = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["orden", "id"]

    def __str__(self):
        return f"{self.atributo}: {self.valor}"
    
class Mensaje(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField()
    asunto = models.CharField(max_length=150)
    mensaje = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} - {self.asunto}"

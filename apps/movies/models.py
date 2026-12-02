from django.db import models
from django.urls import reverse_lazy

class BaseName(models.Model):
    name = models.CharField(max_length=150, verbose_name='Nombre Completo / Zona')
    created = models.DateTimeField(auto_now=False, auto_now_add=True)
    updated = models.DateTimeField(auto_now=True, auto_now_add=False)

    class Meta:
        abstract = True

    def __str__(self):
        return self.name

class Categories(BaseName):
    minimum_age = models.IntegerField(verbose_name='Cupo Máximo de Perros por Paseo')

    class Meta:
        verbose_name = 'Zona de Cobertura'
        verbose_name_plural = 'Zonas de Cobertura'

class Movies(BaseName):
    description = models.CharField(
        max_length=256,
        verbose_name='RUT, Antecedentes y Estado (Verificado / Pendiente)'
    )
    image = models.ImageField(
        upload_to='paseadores_docs',
        verbose_name='Respaldo Cédula de Identidad / Comprobante Domicilio'
    )
    release_date = models.DateField(verbose_name='Fecha de Validación (YYYY-MM-DD)')
    category = models.ForeignKey(
        Categories,
        on_delete=models.CASCADE,
        verbose_name='Zona / Comuna Asignada'
    )

    class Meta:
        verbose_name = 'Paseador'
        verbose_name_plural = 'Paseadores'

    def get_edit_url(self):
        return reverse_lazy('movies:movies-edit', kwargs={'pk': self.pk})

    def get_delete_url(self):
        return reverse_lazy('movies:movies-delete', kwargs={'pk': self.pk})

    def get_detail_url(self):
        return reverse_lazy('movies:movies-detail', kwargs={'pk': self.pk})
from django.db import models


class Xabar(models.Model):
    ism = models.CharField(max_length=100)
    familiya = models.CharField(max_length=100)
    telefon = models.CharField(max_length=20)
    email = models.EmailField()
    xabar = models.TextField()
    yaratilgan = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.ism} {self.familiya}"

    class Meta:
        ordering = ['-yaratilgan']
        verbose_name = "Xabar"
        verbose_name_plural = "Xabarlar"

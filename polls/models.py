from django.db import models
from filer.fields.image import FilerImageField
from django.utils.html import format_html

# Create your models here.


class Slider(models.Model):
    name = models.CharField("Название",max_length=255)

    class Meta:
        verbose_name = "Сладер"
        verbose_name_plural = "Сладеры"

    def __str__(self):
        return self.name


class Slide(models.Model):
    slider = models.ForeignKey(
        Slider,
        on_delete=models.CASCADE,
        related_name='slides',
        verbose_name="Сладер"
    )
    name = models.CharField("Название", max_length=255, default="Без названия")
    image = FilerImageField(verbose_name="Изображение", on_delete=models.CASCADE)

    order = models.PositiveIntegerField(verbose_name="Порядок", default=0)

    


    class Meta:
        verbose_name = "Слайд"
        verbose_name_plural = "Слайды"
        ordering = ['order']
    
    def __str__(self):
        return self.name
    
    def image_preview(self):
        if self.image:
            return format_html(
                "<img src='{}' width='100' height='100' />",
                self.image.url
            )
        return "Нет изображения"

    image_preview.short_description = "Превью изображения"

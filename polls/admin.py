from django.contrib import admin
from .models import Slider, Slide
from adminsortable2.admin import SortableAdminMixin, SortableInlineAdminMixin, SortableAdminBase
# Register your models here.



class SlideInline(SortableInlineAdminMixin, admin.TabularInline):
    model = Slide
    extra = 1

    fields = ('name', 'image', 'order')

    ordering = ('order', )


@admin.register(Slider)
class SliderAdmin(SortableAdminBase, admin.ModelAdmin):
    inlines = [SlideInline]


@admin.register(Slide)
class SlideAdmin(SortableAdminMixin, admin.ModelAdmin):
    list_display = ('name', 'slider', 'order')

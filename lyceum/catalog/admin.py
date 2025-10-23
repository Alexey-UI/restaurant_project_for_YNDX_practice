__all__ = [
    'CategoryAdmin',
    'TagAdmin',
    'MainImageInline',
    'ItemImageInline',
    'ItemAdmin',
]

from django import forms
from django.contrib import admin
from django_ckeditor_5.widgets import CKEditor5Widget

import catalog.models


@admin.register(catalog.models.Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        catalog.models.Category.name.field.name,
        catalog.models.Category.is_published.field.name,
        catalog.models.Category.weight.field.name,
    )
    list_editable = (
        catalog.models.Category.is_published.field.name,
        catalog.models.Category.weight.field.name,
    )
    search_fields = (
        catalog.models.Category.name.field.name,
        catalog.models.Category.slug.field.name,
    )
    list_filter = (catalog.models.Category.is_published.field.name,)
    ordering = (catalog.models.Category.weight.field.name,)


@admin.register(catalog.models.Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        catalog.models.Tag.name.field.name,
        catalog.models.Tag.is_published.field.name,
        catalog.models.Tag.slug.field.name,
    )
    list_editable = (catalog.models.Tag.is_published.field.name,)
    search_fields = (
        catalog.models.Tag.name.field.name,
        catalog.models.Tag.slug.field.name,
    )
    list_filter = (catalog.models.Tag.is_published.field.name,)


class MainImageInline(admin.StackedInline):
    model = catalog.models.MainImage
    extra = 0
    max_num = 1
    fields = ('image', 'preview')
    readonly_fields = ('preview',)

    @admin.display(description='Превью')
    def preview(self, obj):
        return obj.preview()


class ItemImageInline(admin.TabularInline):
    model = catalog.models.ItemImages
    extra = 1
    fields = ('image', 'preview')
    readonly_fields = ('preview',)

    @admin.display(description='Превью')
    def preview(self, obj):
        return obj.preview()


class ItemAdminForm(forms.ModelForm):
    text = forms.CharField(widget=CKEditor5Widget(config_name='default'))

    class Meta:
        model = catalog.models.Item
        fields = '__all__'


@admin.register(catalog.models.Item)
class ItemAdmin(admin.ModelAdmin):
    form = ItemAdminForm
    list_display = (
        'id',
        catalog.models.Item.name.field.name,
        'preview',
        catalog.models.Item.is_published.field.name,
    )
    inlines = [MainImageInline, ItemImageInline]
    list_editable = (catalog.models.Item.is_published.field.name,)
    list_display_links = (catalog.models.Item.name.field.name,)
    search_fields = (
        catalog.models.Item.name.field.name,
        catalog.models.Item.text.field.name,
    )
    list_filter = (
        catalog.models.Item.is_published.field.name,
        catalog.models.Item.category.field.name,
        catalog.models.Item.tags.field.name,
    )
    filter_horizontal = (catalog.models.Item.tags.field.name,)

    @admin.display(description='Главная картинка')
    def preview(self, obj):
        if (
            hasattr(obj, 'main_image')
            and obj.main_image
            and obj.main_image.image
        ):
            return obj.main_image.preview()
        return '—'

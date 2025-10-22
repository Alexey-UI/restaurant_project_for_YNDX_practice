from django.contrib import admin
from django.utils.safestring import mark_safe
from sorl.thumbnail import get_thumbnail

import catalog.models


@admin.register(catalog.models.Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        "id",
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
        "id",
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


class ItemImageInline(admin.TabularInline):
    model = catalog.models.ItemImages
    extra = 1
    fields = ("image", "preview")
    readonly_fields = ("preview",)

    def preview(self, obj):
        if obj.image:
            thumb = get_thumbnail(
                obj.image, "100x100", crop="center", quality=80
            )
            return mark_safe(
                f'<img src="{thumb.url}" width="100" height="100" />'
            )
        return "—"


@admin.register(catalog.models.Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        catalog.models.Item.name.field.name,
        "main_preview",
        catalog.models.Item.is_published.field.name,
    )
    inlines = [ItemImageInline]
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

    def main_preview(self, obj):
        if obj.main_image:
            thumb = get_thumbnail(
                obj.main_image, "60x60", crop="center", quality=70
            )
            return mark_safe(
                f'<img src="{thumb.url}" width="60" height="60" />'
            )
        return "—"

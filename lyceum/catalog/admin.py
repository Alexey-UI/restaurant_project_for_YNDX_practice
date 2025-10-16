from django.contrib import admin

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


@admin.register(catalog.models.Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        catalog.models.Item.name.field.name,
        catalog.models.Item.is_published.field.name,
    )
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

from django.contrib import admin

from catalog.models import Category, Item, Tag


def h(model, field):
    return model._meta.get_field(field).name


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        h(Category, "name"),
        h(Category, "is_published"),
        h(Category, "weight"),
    )
    list_editable = (
        h(Category, "is_published"),
        h(Category, "weight"),
    )
    search_fields = (
        h(Category, "name"),
        h(Category, "slug"),
    )
    list_filter = (h(Category, "is_published"),)
    ordering = (h(Category, "weight"),)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        h(Tag, "name"),
        h(Tag, "is_published"),
        h(Tag, "slug"),
    )
    list_editable = (h(Tag, "is_published"),)
    search_fields = (
        h(Tag, "name"),
        h(Tag, "slug"),
    )
    list_filter = (h(Tag, "is_published"),)


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        h(Item, "name"),
        h(Item, "is_published"),
    )
    list_editable = (h(Item, "is_published"),)
    list_display_links = (h(Item, "name"),)
    search_fields = (
        h(Item, "name"),
        h(Item, "text"),
    )
    list_filter = (
        h(Item, "is_published"),
        h(Item, "category"),
        h(Item, "tags"),
    )
    filter_horizontal = (h(Item, "tags"),)

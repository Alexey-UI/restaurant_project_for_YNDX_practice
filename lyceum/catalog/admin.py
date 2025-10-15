from django.contrib import admin

from catalog.models import Category, Item, Tag


@admin.register(Category)
class CatalogCategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "is_published", "weight")
    list_editable = ("is_published", "weight")
    search_fields = ("name", "slug")
    list_filter = ("is_published",)
    ordering = ("weight",)


@admin.register(Tag)
class CatalogTagAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "is_published", "slug")
    list_editable = ("is_published",)
    search_fields = ("name", "slug")
    list_filter = ("is_published",)


@admin.register(Item)
class CatalogItemAdmin(admin.ModelAdmin):
    list_display = ("name", "is_published")
    list_editable = ("is_published",)
    list_display_links = ("name",)
    search_fields = ("name", "text")
    list_filter = ("is_published", "category", "tags")
    filter_horizontal = ("tags",)

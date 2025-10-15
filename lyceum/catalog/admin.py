from django.contrib import admin

from catalog.models import Category, Item, Tag

NAME = "name"
SLUG = "slug"
WEIGHT = "weight"
IS_PUBLISHED = "is_published"
ID = "id"
TAGS = "tags"
CATEGORY = "category"
TEXT = "text"


@admin.register(Category)
class CatalogCategoryAdmin(admin.ModelAdmin):
    list_display = (ID, NAME, IS_PUBLISHED, WEIGHT)
    list_editable = (IS_PUBLISHED, WEIGHT)
    search_fields = (NAME, SLUG)
    list_filter = (IS_PUBLISHED,)
    ordering = (WEIGHT,)


@admin.register(Tag)
class CatalogTagAdmin(admin.ModelAdmin):
    list_display = (ID, NAME, IS_PUBLISHED, SLUG)
    list_editable = (IS_PUBLISHED,)
    search_fields = (NAME, SLUG)
    list_filter = (IS_PUBLISHED,)


@admin.register(Item)
class CatalogItemAdmin(admin.ModelAdmin):
    list_display = (NAME, IS_PUBLISHED)
    list_editable = (IS_PUBLISHED,)
    list_display_links = (NAME,)
    search_fields = (NAME, TEXT)
    list_filter = (IS_PUBLISHED, CATEGORY, TAGS)
    filter_horizontal = (TAGS,)

__all__ = [
    'CategoryAdmin',
    'TagAdmin',
    'MainImageInline',
    'ItemImageInline',
    'ItemAdmin',
]

from django.contrib import admin

import catalog.models
from feedback.models import Feedback, StatusLog


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'mail', 'status', 'created_on')
    list_filter = ('status', 'created_on')
    search_fields = ('name', 'mail', 'text')

    def save_model(self, request, obj, form, change):
        if change:
            old_obj = Feedback.objects.get(pk=obj.pk)
            if old_obj.status != obj.status:
                StatusLog.objects.create(
                    feedback=obj,
                    user=(
                        request.user if request.user.is_authenticated else None
                    ),
                    from_status=old_obj.status,
                    to_status=obj.status,
                )

        super().save_model(request, obj, form, change)


@admin.register(StatusLog)
class StatusLogAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'feedback',
        'user',
        'from_status',
        'to_status',
        'timestamp',
    )
    list_filter = ('to_status', 'timestamp')
    readonly_fields = ('timestamp',)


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


@admin.register(catalog.models.Item)
class ItemAdmin(admin.ModelAdmin):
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

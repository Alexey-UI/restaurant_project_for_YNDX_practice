__all__ = [
    'FeedbackAdmin',
    'StatusLogAdmin',
    'PersonalDataAdmin',
    'FeedbackFileInline',
]

from django.contrib import admin

from feedback.models import (
    Feedback,
    FeedbackFile,
    FeedbackPersonalData,
    StatusLog,
)


@admin.register(FeedbackPersonalData)
class PersonalDataAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'mail')
    search_fields = ('name', 'mail')

    def has_delete_permission(self, request, obj=None):
        if obj and hasattr(obj, 'feedback'):
            return False

        return super().has_delete_permission(request, obj)

    def has_change_permission(self, request, obj=None):
        return False


class FeedbackFileInline(admin.TabularInline):
    model = FeedbackFile
    extra = 0


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('id', 'personal_data', 'status', 'created_on')
    list_filter = ('status', 'created_on')
    search_fields = ('personal_data__name', 'personal_data__mail', 'text')
    inlines = [FeedbackFileInline]

    def save_model(self, request, obj, form, change):
        if change:
            old_obj = Feedback.objects.get(pk=obj.pk)
            if old_obj.status != obj.status:
                StatusLog.objects.create(
                    feedback=obj,
                    user=request.user,
                    from_field=old_obj.status,
                    to=obj.status,
                )

        super().save_model(request, obj, form, change)


@admin.register(StatusLog)
class StatusLogAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'feedback',
        'user',
        'from_field',
        'to',
        'timestamp',
    )
    readonly_fields = ('timestamp',)

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

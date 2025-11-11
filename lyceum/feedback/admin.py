__all__ = ()

from django.contrib import admin

from feedback.models import (
    Feedback,
    FeedbackFile,
    FeedbackPersonalData,
    StatusLog,
)


@admin.register(FeedbackPersonalData)
class PersonalDataAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        FeedbackPersonalData.name.field.name,
        FeedbackPersonalData.mail.field.name,
    )
    search_fields = (
        FeedbackPersonalData.name.field.name,
        FeedbackPersonalData.mail.field.name,
    )

    actions = None
    can_delete = False

    def has_change_permission(self, request, obj=None):
        return False


class FeedbackFileInline(admin.TabularInline):
    model = FeedbackFile
    can_delete = False
    extra = 0


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        Feedback.personal_data.field.name,
        Feedback.status.field.name,
        Feedback.created_on.field.name,
    )
    list_filter = (
        Feedback.status.field.name,
        Feedback.created_on.field.name,
    )
    search_fields = (
        f'{Feedback.personal_data.field.name}__'
        f'{FeedbackPersonalData.name.field.name}',
        f'{Feedback.personal_data.field.name}__'
        f'{FeedbackPersonalData.mail.field.name}',
        Feedback.text.field.name,
    )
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
        StatusLog.feedback.field.name,
        StatusLog.user.field.name,
        StatusLog.from_field.field.name,
        StatusLog.to.field.name,
        StatusLog.timestamp.field.name,
    )
    readonly_fields = (StatusLog.timestamp.field.name,)

    actions = None
    can_delete = False

    def has_delete_permission(self, request, obj=None):
        return False

    def has_change_permission(self, request, obj=None):
        return False

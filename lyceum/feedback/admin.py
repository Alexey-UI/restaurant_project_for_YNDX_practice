__all__ = ['FeedbackAdmin', 'StatusLogAdmin']

from django.contrib import admin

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
    list_filter = ('to', 'timestamp')
    readonly_fields = ('timestamp',)

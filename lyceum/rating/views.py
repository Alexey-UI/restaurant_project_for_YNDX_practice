from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse
from django.views import View

from catalog.models import Item
from rating.forms import RatingForm
from rating.models import Rating


class SetRatingView(LoginRequiredMixin, View):
    http_method_names = ['post']

    def post(self, request, item_id, *args, **kwargs):
        item = get_object_or_404(Item, pk=item_id)
        form = RatingForm(request.POST)
        if form.is_valid():
            value = int(form.cleaned_data['value'])
            rating, created = Rating.objects.get_or_create(
                user=request.user,
                item=item,
                defaults={'value': value},
            )
            if not created:
                rating.value = value
                rating.save(update_fields=['value', 'updated'])

        return redirect(
            reverse('catalog:item-detail', kwargs={'item_id': item.pk}),
        )


class DeleteRatingView(LoginRequiredMixin, View):
    http_method_names = ['post']

    def post(self, request, item_id, *args, **kwargs):
        item = get_object_or_404(Item, pk=item_id)
        Rating.objects.filter(user=request.user, item=item).delete()
        return redirect(
            reverse('catalog:item-detail', kwargs={'item_id': item.pk}),
        )

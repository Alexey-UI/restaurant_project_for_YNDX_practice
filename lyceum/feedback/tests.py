__all__ = ['FeedbackTests']

from django.test import TestCase
from django.urls import reverse

from feedback.forms import FeedbackForm


class FeedbackTests(TestCase):
    def test_form_in_context(self):
        response = self.client.get(reverse('feedback:feedback'))
        self.assertIn('form', response.context)

    def test_form_labels_and_help_texts(self):
        form = FeedbackForm()
        self.assertEqual(form.fields['text'].label, 'Что не так, брат?')
        self.assertEqual(
            form.fields['text'].help_text, 'Введите текст обращения',
        )

    def test_redirect_after_post(self):
        data = {
            'name': 'Michael Jordan',
            'mail': 'jordan@pupupu.com',
            'text': 'I want Hachapuryyy!!!!!',
        }
        response = self.client.post(reverse('feedback:feedback'), data)
        self.assertEqual(response.status_code, 302)

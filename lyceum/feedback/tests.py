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
            form.fields['text'].help_text,
            'Введите текст обращения',
        )

    def test_redirect_after_post(self):
        data = {
            'name': 'Michael Jordan',
            'mail': 'jordan@pupupu.com',
            'text': 'I want Hachapuryyy!!!!!',
        }

        # проверяем редирект на ту же вьюху
        response = self.client.post(reverse('feedback:feedback'), data)
        self.assertRedirects(response, reverse('feedback:feedback'))

        follow_response = self.client.get(reverse('feedback:feedback'))
        self.assertEqual(follow_response.status_code, 200)

    def test_redirect_after_post_and_message(self):
        data = {
            'name': 'Michael Jordan',
            'mail': 'jordan@pupupu.com',
            'text': 'I want Hachapuryyy!!!!!',
        }

        response = self.client.post(
            reverse('feedback:feedback'),
            data,
            follow=True,
        )

        self.assertEqual(response.status_code, 200)

        messages = list(response.context.get('messages') or [])
        self.assertTrue(messages, 'хотя бы 1 message')

        self.assertTrue(
            any('Форма успешно отправлена.' in str(m) for m in messages),
            'Ждём "Форма успешно отправлена." в messages',
        )

    def test_form_errors_displayed(self):
        data = {
            'name': '',
            'mail': 'not-an-email',
            'text': '',
        }

        response = self.client.post(reverse('feedback:feedback'), data)
        self.assertEqual(response.status_code, 200)

        form = response.context['form']
        self.assertFalse(form.is_valid())

        self.assertFormError(form, 'mail', 'Enter a valid email address.')
        self.assertFormError(form, 'text', 'This field is required.')

        self.assertContains(response, 'field-errors')

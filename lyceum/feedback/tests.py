__all__ = ['FeedbackTests']

from django.contrib.admin.sites import AdminSite
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.test.client import RequestFactory
from django.urls import reverse

from feedback.admin import FeedbackAdmin
from feedback.forms import FeedbackForm
from feedback.models import Feedback, StatusLog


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

    def test_feedback_created_in_db_after_post(self):
        data = {
            'name': 'Putin',
            'mail': 'red@kremlin.com',
            'text': 'Hello',
        }
        response = self.client.post(reverse('feedback:feedback'), data)
        self.assertEqual(response.status_code, 302)

        feedbacks = Feedback.objects.all()
        self.assertEqual(feedbacks.count(), 1, 'Ожидаем запись в Feedback')

        fb = feedbacks.first()
        self.assertEqual(fb.name, 'Putin')
        self.assertEqual(fb.mail, 'red@kremlin.com')
        self.assertEqual(fb.text, 'Hello')
        self.assertEqual(fb.status, Feedback.Status.RECEIVED)

    def test_feedback_status_default_value(self):
        fb = Feedback.objects.create(
            name='Alexey',
            mail='alexey@pochta.com',
            text='ку',
        )
        self.assertEqual(fb.status, Feedback.Status.RECEIVED)

    def test_status_log_created_on_status_change_in_admin(self):
        user = get_user_model()
        admin_user = user.objects.create_superuser(
            username='alex',
            email='alex@pochta.com',
            password='Louvre',
        )

        fb = Feedback.objects.create(
            name='Bond',
            mail='james@bond.com',
            text='007',
            status=Feedback.Status.RECEIVED,
        )

        site = AdminSite()
        feedback_admin = FeedbackAdmin(Feedback, site)

        request = RequestFactory().post('/')
        request.user = admin_user

        fb.status = Feedback.Status.ANSWERED
        feedback_admin.save_model(
            request=request,
            obj=fb,
            form=None,
            change=True,
        )

        logs = StatusLog.objects.filter(feedback=fb)
        self.assertEqual(logs.count(), 1, 'Ожидаем запись в StatusLog')

        log = logs.first()
        self.assertEqual(log.from_field, Feedback.Status.RECEIVED)
        self.assertEqual(log.to_field, Feedback.Status.ANSWERED)
        self.assertIsNotNone(log.timestamp)

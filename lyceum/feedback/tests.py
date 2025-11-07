__all__ = ['FeedbackTests']


import shutil
import tempfile

from django.conf import settings
from django.contrib.admin.sites import AdminSite
from django.contrib.auth import get_user_model
from django.core import mail
from django.test import override_settings, TestCase
from django.test.client import RequestFactory
from django.urls import reverse


from feedback.admin import FeedbackAdmin
from feedback.forms import AuthorForm, FeedbackForm, FilesForm
from feedback.models import (
    Feedback,
    FeedbackFile,
    FeedbackPersonalData,
    StatusLog,
)


@override_settings(MEDIA_ROOT=tempfile.mkdtemp())
class FeedbackTests(TestCase):
    def tearDown(self):
        shutil.rmtree(settings.MEDIA_ROOT, ignore_errors=True)

    def test_form_in_context(self):
        response = self.client.get(reverse('feedback:feedback'))
        self.assertIn('author_form', response.context)
        self.assertIn('feedback_form', response.context)
        self.assertIn('files_form', response.context)
        self.assertIsInstance(response.context['author_form'], AuthorForm)
        self.assertIsInstance(response.context['feedback_form'], FeedbackForm)
        self.assertIsInstance(response.context['files_form'], FilesForm)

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

        author_form = response.context['author_form']
        feedback_form = response.context['feedback_form']

        self.assertFalse(author_form.is_valid())
        self.assertFalse(feedback_form.is_valid())

        self.assertFormError(
            response.context['author_form'],
            'mail',
            'Enter a valid email address.',
        )

        self.assertFormError(
            response.context['feedback_form'],
            'text',
            'This field is required.',
        )

        self.assertContains(response, 'field-errors')

        self.assertContains(response, 'Enter a valid email address.')
        self.assertContains(response, 'This field is required.')

    def test_feedback_created_in_db_after_post(self):
        data = {'name': 'Putin', 'mail': 'red@kremlin.com', 'text': 'Hello'}
        response = self.client.post(reverse('feedback:feedback'), data)
        self.assertEqual(response.status_code, 302)

        pdatas = FeedbackPersonalData.objects.all()
        pdata = pdatas.first()

        feedbacks = Feedback.objects.all()
        self.assertEqual(feedbacks.count(), 1)
        fb = feedbacks.first()
        self.assertEqual(fb.personal_data, pdata)
        self.assertEqual(fb.status, Feedback.Status.RECEIVED)
        self.assertEqual(fb.text, 'Hello')

    def test_personal_data_created_in_db_after_post(self):
        data = {'name': 'Putin', 'mail': 'red@kremlin.com', 'text': 'Hello'}
        response = self.client.post(reverse('feedback:feedback'), data)
        self.assertEqual(response.status_code, 302)

        pdatas = FeedbackPersonalData.objects.all()
        self.assertEqual(pdatas.count(), 1)
        pdata = pdatas.first()
        self.assertEqual(pdata.name, 'Putin')
        self.assertEqual(pdata.mail, 'red@kremlin.com')

    def test_feedback_status_default_value(self):
        pd = FeedbackPersonalData.objects.create(
            name='Alexey',
            mail='alexey@pochta.com',
        )
        fb = Feedback.objects.create(personal_data=pd, text='ку')
        self.assertEqual(fb.status, Feedback.Status.RECEIVED)

    def test_feedback_files_created(self):
        from django.core.files.uploadedfile import SimpleUploadedFile

        file1 = SimpleUploadedFile(
            'test1.txt',
            b'hello',
            content_type='text/plain',
        )
        file2 = SimpleUploadedFile(
            'test2.txt',
            b'world',
            content_type='text/plain',
        )

        data = {
            'name': 'Pavel',
            'mail': 'pavel_durov@mail.ru',
            'text': ':))',
            'files': [file1, file2],
        }
        response = self.client.post(
            reverse('feedback:feedback'),
            data,
            format='multipart',
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(FeedbackFile.objects.count(), 2)

    def test_confirmation_email_sent(self):
        data = {'name': 'Lol', 'mail': 'lol@mail.com', 'text': 'lol'}
        response = self.client.post(reverse('feedback:feedback'), data)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn('Ваше обращение получено', mail.outbox[0].subject)
        self.assertIn('lol', mail.outbox[0].body)

    def test_status_log_created_on_status_change_in_admin(self):
        user = get_user_model()
        admin_user = user.objects.create_superuser(
            username='alex',
            email='alex@pochta.com',
            password='Louvre',
        )

        pd = FeedbackPersonalData.objects.create(
            name='Bond',
            mail='james@bond.com',
        )
        fb = Feedback.objects.create(
            personal_data=pd,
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
        self.assertEqual(log.to, Feedback.Status.ANSWERED)
        self.assertIsNotNone(log.timestamp)

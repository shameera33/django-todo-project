
from datetime import date, timedelta

from django.test import SimpleTestCase
from django.urls import reverse


class TaskFlowViewTests(SimpleTestCase):

    def setUp(self):
        self.due_date = (
            date.today() + timedelta(days=7)
        ).strftime('%Y-%m-%d')

    # Test 1: Home page loads
    def test_home_page_loads(self):
        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Django Form')

    # Test 2: HTML form page loads
    def test_html_form_page_loads(self):
        response = self.client.get(reverse('html_form'))

        self.assertEqual(response.status_code, 200)

    # Test 3: Django form page loads
    def test_django_form_page_loads(self):
        response = self.client.get(reverse('django_form'))

        self.assertEqual(response.status_code, 200)

    # Test 4: Success page loads
    def test_success_page_loads(self):
        response = self.client.get(reverse('success'))

        self.assertEqual(response.status_code, 200)

    # Test 5: Django Form accepts valid data
    def test_django_form_accepts_valid_data(self):
        response = self.client.post(
            reverse('django_form'),
            {
                'title': 'Learn Django',
                'description': 'Learn Django forms and validation',
                'priority': 'high',
                'due_date': self.due_date,
            },
            follow=True
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            'Your task details passed validation successfully.'
        )

    # Test 6: HTML form rejects empty title
    def test_html_form_rejects_empty_title(self):
        response = self.client.post(
            reverse('html_form'),
            {
                'title': '',
                'description': 'Learn Django',
                'priority': 'low',
                'due_date': self.due_date,
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Task title is required.')

    # Test 7: Django Form rejects numeric-only title
    def test_django_form_rejects_numeric_title(self):
        response = self.client.post(
            reverse('django_form'),
            {
                'title': '12345',
                'description': 'Practice Django forms',
                'priority': 'low',
                'due_date': self.due_date,
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            'Task title cannot contain only numbers.'
        )

    # Test 8: Django Form rejects past due date
    def test_django_form_rejects_past_due_date(self):
        past_date = (
            date.today() - timedelta(days=1)
        ).strftime('%Y-%m-%d')

        response = self.client.post(
            reverse('django_form'),
            {
                'title': 'Learn Django',
                'description': 'Practice Django forms',
                'priority': 'low',
                'due_date': past_date,
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            'Due date cannot be in the past.'
        )

    # Test 9: Django Form rejects short description for high priority
    def test_django_form_rejects_short_description_for_high_priority(self):
        response = self.client.post(
            reverse('django_form'),
            {
                'title': 'Learn Django',
                'description': 'Short',
                'priority': 'high',
                'due_date': self.due_date,
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            'For high-priority tasks, description must contain at least 10 characters.'
        )

    # Test 10: HTML Form accepts valid data
    def test_html_form_accepts_valid_data(self):
        response = self.client.post(
            reverse('html_form'),
            {
                'title': 'Learn Django',
                'description': 'Practice Django forms',
                'priority': 'high',
                'due_date': self.due_date,
            },
            follow=True
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            'Your task details passed validation successfully.'
        )

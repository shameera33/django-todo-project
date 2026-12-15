
from datetime import date, timedelta

from django.test import TestCase
from django.urls import reverse

from .models import Task


class TaskFlowViewTests(TestCase):

    def setUp(self):
        self.due_date = (
            date.today() + timedelta(days=7)
        ).strftime('%Y-%m-%d')

        self.task = Task.objects.create(
            title='Learn Django',
            description='Practice Django development',
            priority='Medium',
            due_date=date.today() + timedelta(days=7)
        )

    # Test 1: Home page loads
    def test_home_page_loads(self):
        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)

    # Test 2: Task creation works
    def test_create_task(self):
        response = self.client.post(
            reverse('home'),
            {
                'title': 'Build Django Project',
                'description': 'Practice Django development',
                'priority': 'High',
                'due_date': self.due_date,
            }
        )

        self.assertRedirects(response, reverse('task_list'))

        self.assertTrue(
            Task.objects.filter(title='Build Django Project').exists()
        )

    # Test 3: Task listing page loads
    def test_task_list_loads(self):
        response = self.client.get(reverse('task_list'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Learn Django')

    # Test 4: Edit page loads with existing task
    def test_edit_task_page_loads(self):
        response = self.client.get(
            reverse('edit_task', args=[self.task.id])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Learn Django')

    # Test 5: Existing task can be updated
    def test_edit_task(self):
        response = self.client.post(
            reverse('edit_task', args=[self.task.id]),
            {
                'title': 'Learn Python',
                'description': 'Practice Python programming',
                'priority': 'High',
                'due_date': self.due_date,
            }
        )

        self.assertRedirects(response, reverse('task_list'))

        self.task.refresh_from_db()

        self.assertEqual(self.task.title, 'Learn Python')
        self.assertEqual(self.task.priority, 'High')

    # Test 6: Numeric-only title is rejected
    def test_numeric_title_is_rejected(self):
        response = self.client.post(
            reverse('home'),
            {
                'title': '12345',
                'description': 'Practice Django',
                'priority': 'Low',
                'due_date': self.due_date,
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            'Task title cannot contain only numbers.'
        )

    # Test 7: Past due date is rejected
    def test_past_due_date_is_rejected(self):
        past_date = (
            date.today() - timedelta(days=1)
        ).strftime('%Y-%m-%d')

        response = self.client.post(
            reverse('home'),
            {
                'title': 'Learn Django',
                'description': 'Practice Django',
                'priority': 'Low',
                'due_date': past_date,
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            'Due date cannot be in the past.'
        )

    # Test 8: Task completion works
    def test_toggle_task_completion(self):
        response = self.client.post(
            reverse('toggle_task', args=[self.task.id])
        )

        self.assertRedirects(response, reverse('task_list'))

        self.task.refresh_from_db()

        self.assertTrue(self.task.is_completed)

    # Test 9: Task deletion works after confirmation
    def test_delete_task(self):
        response = self.client.post(
            reverse('delete_task', args=[self.task.id])
        )

        self.assertRedirects(response, reverse('task_list'))

        self.assertFalse(
            Task.objects.filter(id=self.task.id).exists()
        )

    # Test 10: Delete cannot happen through GET
    def test_delete_task_rejects_get_request(self):
        response = self.client.get(
            reverse('delete_task', args=[self.task.id])
        )

        self.assertEqual(response.status_code, 405)

        self.assertTrue(
            Task.objects.filter(id=self.task.id).exists()
        )

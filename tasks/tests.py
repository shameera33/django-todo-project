from datetime import date, timedelta

def test_html_form_rejects_empty_title(self):
    response = self.client.post(
        reverse('html_form'),
        {
            'title': '',
            'description': 'Learn Django',
            'priority': 'low',
            'due_date': (
                date.today() + timedelta(days=7)
            ).strftime('%Y-%m-%d'),
        }
    )

    self.assertEqual(response.status_code, 200)
    self.assertContains(response, 'Task title is required.')


def test_django_form_rejects_numeric_title(self):
    response = self.client.post(
        reverse('django_form'),
        {
            'title': '12345',
            'description': 'Practice Django forms',
            'priority': 'low',
            'due_date': (
                date.today() + timedelta(days=7)
            ).strftime('%Y-%m-%d'),
        }
    )

    self.assertEqual(response.status_code, 200)
    self.assertContains(
        response,
        'Task title cannot contain only numbers.'
    )


def test_django_form_accepts_valid_data(self):
    response = self.client.post(
        reverse('django_form'),
        {
            'title': 'Learn Django',
            'description': 'Practice Django forms and validation',
            'priority': 'high',
            'due_date': (
                date.today() + timedelta(days=7)
            ).strftime('%Y-%m-%d'),
        },
        follow=True
    )

    self.assertRedirects(response, reverse('success'))

    self.assertContains(
        response,
        'Your task details passed validation successfully.'
    )
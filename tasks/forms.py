from datetime import date

from django import forms


class TaskForm(forms.Form):

    title = forms.CharField(
        label='Task Title',
        min_length=3,
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter task title',
        })
    )

    description = forms.CharField(
        label='Description',
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Describe your task',
            'rows': 4,
        })
    )

    priority = forms.ChoiceField(
        label='Priority',
        choices=[
            ('', 'Select priority'),
            ('low', 'Low'),
            ('medium', 'Medium'),
            ('high', 'High'),
        ],
        widget=forms.Select(attrs={
            'class': 'form-control',
        })
    )

    due_date = forms.DateField(
        label='Due Date',
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date',
        })
    )

    # Field-level validation for title
    def clean_title(self):
        title = self.cleaned_data['title']

        if title.isdigit():
            raise forms.ValidationError(
                'Task title cannot contain only numbers.'
            )

        return title

    # Field-level validation for due date
    def clean_due_date(self):
        due_date = self.cleaned_data['due_date']

        if due_date < date.today():
            raise forms.ValidationError(
                'Due date cannot be in the past.'
            )

        return due_date

    # Form-wide validation
    def clean(self):
        cleaned_data = super().clean()

        priority = cleaned_data.get('priority')
        description = cleaned_data.get('description')

        if priority == 'high' and description:
            if len(description) < 10:
                self.add_error(
                    'description',
                    'For high-priority tasks, description must contain at least 10 characters.'
                )

        return cleaned_data
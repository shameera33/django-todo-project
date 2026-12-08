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
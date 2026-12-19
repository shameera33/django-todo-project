from datetime import date

from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers

from tasks.models import Task


class TaskSerializer(serializers.ModelSerializer):

    class Meta:
        model = Task
        fields = [
            'id',
            'title',
            'description',
            'priority',
            'due_date',
            'is_completed',
            'created_at',
        ]
        read_only_fields = ['id', 'is_completed', 'created_at']

    def validate_title(self, value):
        value = value.strip()

        if len(value) < 3:
            raise serializers.ValidationError(
                'Title must be at least 3 characters.'
            )

        if len(value) > 100:
            raise serializers.ValidationError(
                'Title must be at most 100 characters.'
            )

        if value.isdigit():
            raise serializers.ValidationError(
                'Task title cannot contain only numbers.'
            )

        return value

    def validate_due_date(self, value):
        changed = self.instance is None or self.instance.due_date != value

        if value and changed and value < date.today():
            raise serializers.ValidationError(
                'Due date cannot be in the past.'
            )

        return value

    def validate(self, attrs):
        priority = attrs.get(
            'priority', getattr(self.instance, 'priority', None)
        )
        description = attrs.get(
            'description', getattr(self.instance, 'description', '')
        )

        if priority == 'High' and description and len(description) < 10:
            raise serializers.ValidationError({
                'description': 'For high-priority tasks, description must '
                               'contain at least 10 characters.'
            })

        return attrs


class SignUpSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        style={'input_type': 'password'}
    )
    password2 = serializers.CharField(
        write_only=True,
        style={'input_type': 'password'}
    )

    class Meta:
        model = User
        fields = ['username', 'password', 'password2']

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({
                'secret~+removed': 'Passwords do not match.'
            })

        try:
            validate_password(attrs['password'])
        except DjangoValidationError as error:
            raise serializers.ValidationError({
                'password': list(error.messages)
            })

        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')
        return User.objects.create_user(**validated_data)
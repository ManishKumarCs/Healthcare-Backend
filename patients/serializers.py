from rest_framework import serializers
from .models import Patient


class PatientSerializer(serializers.ModelSerializer):
    """
    Serializer for Patient model
    """
    created_by = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Patient
        fields = [
            'id', 'name', 'email', 'phone', 'date_of_birth', 
            'address', 'created_by', 'created_at', 'updated_at'
        ]
        read_only_fields = ('id', 'created_by', 'created_at', 'updated_at')

    def validate_email(self, value):
        """
        Validate email uniqueness for the current user
        """
        user = self.context['request'].user
        if self.instance:
            # Update case - exclude current instance
            if Patient.objects.filter(
                email=value, 
                created_by=user
            ).exclude(id=self.instance.id).exists():
                raise serializers.ValidationError(
                    "A patient with this email already exists in your records."
                )
        else:
            # Create case
            if Patient.objects.filter(email=value, created_by=user).exists():
                raise serializers.ValidationError(
                    "A patient with this email already exists in your records."
                )
        return value

    def validate_phone(self, value):
        """
        Basic phone validation
        """
        if not value.replace('+', '').replace('-', '').replace(' ', '').isdigit():
            raise serializers.ValidationError("Phone number must contain only digits, +, -, and spaces.")
        return value


class PatientCreateSerializer(PatientSerializer):
    """
    Serializer for creating patients
    """
    def create(self, validated_data):
        validated_data['created_by'] = self.context['request'].user
        return super().create(validated_data)
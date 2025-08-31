from rest_framework import serializers
from .models import Doctor


class DoctorSerializer(serializers.ModelSerializer):
    """
    Serializer for Doctor model
    """
    created_by = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Doctor
        fields = [
            'id', 'name', 'email', 'phone', 'specialization',
            'created_by', 'created_at', 'updated_at'
        ]
        read_only_fields = ('id', 'created_by', 'created_at', 'updated_at')

    def validate_email(self, value):
        """
        Validate email uniqueness
        """
        if self.instance:
            # Update case - exclude current instance
            if Doctor.objects.filter(email=value).exclude(id=self.instance.id).exists():
                raise serializers.ValidationError(
                    "A doctor with this email already exists."
                )
        else:
            # Create case
            if Doctor.objects.filter(email=value).exists():
                raise serializers.ValidationError(
                    "A doctor with this email already exists."
                )
        return value

    def validate_phone(self, value):
        """
        Basic phone validation
        """
        if not value.replace('+', '').replace('-', '').replace(' ', '').isdigit():
            raise serializers.ValidationError("Phone number must contain only digits, +, -, and spaces.")
        return value


class DoctorCreateSerializer(DoctorSerializer):
    """
    Serializer for creating doctors
    """
    def create(self, validated_data):
        validated_data['created_by'] = self.context['request'].user
        return super().create(validated_data)
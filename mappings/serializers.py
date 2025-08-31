from rest_framework import serializers
from .models import PatientDoctorMapping
from patients.serializers import PatientSerializer
from doctors.serializers import DoctorSerializer


class PatientDoctorMappingSerializer(serializers.ModelSerializer):
    """
    Serializer for PatientDoctorMapping model
    """
    patient_details = PatientSerializer(source='patient', read_only=True)
    doctor_details = DoctorSerializer(source='doctor', read_only=True)

    class Meta:
        model = PatientDoctorMapping
        fields = [
            'id', 'patient', 'doctor', 'assigned_date', 'notes',
            'patient_details', 'doctor_details'
        ]
        read_only_fields = ('id', 'assigned_date')

    def validate(self, attrs):
        """
        Validate that both patient and doctor belong to the same user
        """
        request = self.context.get('request')
        if request and hasattr(request, 'user'):
            patient = attrs.get('patient')
            doctor = attrs.get('doctor')
            
            if patient and patient.created_by != request.user:
                raise serializers.ValidationError(
                    "You can only assign doctors to your own patients."
                )
            
            if doctor and doctor.created_by != request.user:
                raise serializers.ValidationError(
                    "You can only assign your own doctors to patients."
                )
        
        return attrs


class PatientDoctorMappingCreateSerializer(serializers.ModelSerializer):
    """
    Serializer for creating patient-doctor mappings
    """
    class Meta:
        model = PatientDoctorMapping
        fields = ['patient', 'doctor', 'notes']

    def validate(self, attrs):
        """
        Validate that both patient and doctor belong to the same user
        """
        request = self.context.get('request')
        if request and hasattr(request, 'user'):
            patient = attrs.get('patient')
            doctor = attrs.get('doctor')
            
            if patient and patient.created_by != request.user:
                raise serializers.ValidationError(
                    "You can only assign doctors to your own patients."
                )
            
            if doctor and doctor.created_by != request.user:
                raise serializers.ValidationError(
                    "You can only assign your own doctors to patients."
                )
        
        return attrs
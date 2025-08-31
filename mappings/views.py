from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import PatientDoctorMapping
from .serializers import PatientDoctorMappingSerializer, PatientDoctorMappingCreateSerializer


class PatientDoctorMappingViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing patient-doctor mappings
    """
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """
        Return mappings for patients/doctors created by the authenticated user only
        """
        return PatientDoctorMapping.objects.filter(
            patient__created_by=self.request.user,
            doctor__created_by=self.request.user
        )

    def get_serializer_class(self):
        """
        Return appropriate serializer based on action
        """
        if self.action == 'create':
            return PatientDoctorMappingCreateSerializer
        return PatientDoctorMappingSerializer

    def create(self, request, *args, **kwargs):
        """
        Create a new patient-doctor mapping
        """
        try:
            serializer = self.get_serializer(data=request.data)
            if serializer.is_valid():
                mapping = serializer.save()
                response_serializer = PatientDoctorMappingSerializer(mapping)
                return Response({
                    'message': 'Patient-doctor mapping created successfully',
                    'mapping': response_serializer.data
                }, status=status.HTTP_201_CREATED)
            
            return Response({
                'message': 'Mapping creation failed',
                'errors': serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)
        
        except Exception as e:
            return Response({
                'message': 'An error occurred while creating mapping',
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def list(self, request, *args, **kwargs):
        """
        List all patient-doctor mappings
        """
        try:
            queryset = self.get_queryset()
            serializer = self.get_serializer(queryset, many=True)
            return Response({
                'message': 'Mappings retrieved successfully',
                'mappings': serializer.data,
                'count': queryset.count()
            }, status=status.HTTP_200_OK)
        
        except Exception as e:
            return Response({
                'message': 'An error occurred while retrieving mappings',
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    @action(detail=False, methods=['get'], url_path='patient/(?P<patient_id>[^/.]+)')
    def get_patient_doctors(self, request, patient_id=None):
        """
        Get all doctors assigned to a specific patient
        """
        try:
            mappings = self.get_queryset().filter(patient_id=patient_id)
            serializer = self.get_serializer(mappings, many=True)
            return Response({
                'message': 'Patient doctors retrieved successfully',
                'mappings': serializer.data,
                'count': mappings.count()
            }, status=status.HTTP_200_OK)
        
        except Exception as e:
            return Response({
                'message': 'An error occurred while retrieving patient doctors',
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def destroy(self, request, *args, **kwargs):
        """
        Delete a patient-doctor mapping
        """
        try:
            mapping = self.get_object()
            mapping.delete()
            return Response({
                'message': 'Patient-doctor mapping deleted successfully'
            }, status=status.HTTP_204_NO_CONTENT)
        
        except PatientDoctorMapping.DoesNotExist:
            return Response({
                'message': 'Mapping not found'
            }, status=status.HTTP_404_NOT_FOUND)
        
        except Exception as e:
            return Response({
                'message': 'An error occurred while deleting mapping',
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Patient
from .serializers import PatientSerializer, PatientCreateSerializer


class PatientViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing patients
    """
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """
        Return patients created by the authenticated user only
        """
        return Patient.objects.filter(created_by=self.request.user)

    def get_serializer_class(self):
        """
        Return appropriate serializer based on action
        """
        if self.action == 'create':
            return PatientCreateSerializer
        return PatientSerializer

    def create(self, request, *args, **kwargs):
        """
        Create a new patient
        """
        try:
            serializer = self.get_serializer(data=request.data)
            if serializer.is_valid():
                patient = serializer.save()
                response_serializer = PatientSerializer(patient)
                return Response({
                    'message': 'Patient created successfully',
                    'patient': response_serializer.data
                }, status=status.HTTP_201_CREATED)
            
            return Response({
                'message': 'Patient creation failed',
                'errors': serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)
        
        except Exception as e:
            return Response({
                'message': 'An error occurred while creating patient',
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def list(self, request, *args, **kwargs):
        """
        List all patients for the authenticated user
        """
        try:
            queryset = self.get_queryset()
            serializer = self.get_serializer(queryset, many=True)
            return Response({
                'message': 'Patients retrieved successfully',
                'patients': serializer.data,
                'count': queryset.count()
            }, status=status.HTTP_200_OK)
        
        except Exception as e:
            return Response({
                'message': 'An error occurred while retrieving patients',
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def retrieve(self, request, *args, **kwargs):
        """
        Retrieve a specific patient
        """
        try:
            patient = self.get_object()
            serializer = self.get_serializer(patient)
            return Response({
                'message': 'Patient retrieved successfully',
                'patient': serializer.data
            }, status=status.HTTP_200_OK)
        
        except Patient.DoesNotExist:
            return Response({
                'message': 'Patient not found'
            }, status=status.HTTP_404_NOT_FOUND)
        
        except Exception as e:
            return Response({
                'message': 'An error occurred while retrieving patient',
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def update(self, request, *args, **kwargs):
        """
        Update a patient
        """
        try:
            partial = kwargs.pop('partial', False)
            patient = self.get_object()
            serializer = self.get_serializer(patient, data=request.data, partial=partial)
            
            if serializer.is_valid():
                patient = serializer.save()
                return Response({
                    'message': 'Patient updated successfully',
                    'patient': serializer.data
                }, status=status.HTTP_200_OK)
            
            return Response({
                'message': 'Patient update failed',
                'errors': serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)
        
        except Patient.DoesNotExist:
            return Response({
                'message': 'Patient not found'
            }, status=status.HTTP_404_NOT_FOUND)
        
        except Exception as e:
            return Response({
                'message': 'An error occurred while updating patient',
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def destroy(self, request, *args, **kwargs):
        """
        Delete a patient
        """
        try:
            patient = self.get_object()
            patient.delete()
            return Response({
                'message': 'Patient deleted successfully'
            }, status=status.HTTP_204_NO_CONTENT)
        
        except Patient.DoesNotExist:
            return Response({
                'message': 'Patient not found'
            }, status=status.HTTP_404_NOT_FOUND)
        
        except Exception as e:
            return Response({
                'message': 'An error occurred while deleting patient',
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
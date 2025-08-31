from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Doctor
from .serializers import DoctorSerializer, DoctorCreateSerializer


class DoctorViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing doctors
    """
    queryset = Doctor.objects.all()
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        """
        Return appropriate serializer based on action
        """
        if self.action == 'create':
            return DoctorCreateSerializer
        return DoctorSerializer

    def create(self, request, *args, **kwargs):
        """
        Create a new doctor
        """
        try:
            serializer = self.get_serializer(data=request.data)
            if serializer.is_valid():
                doctor = serializer.save()
                response_serializer = DoctorSerializer(doctor)
                return Response({
                    'message': 'Doctor created successfully',
                    'doctor': response_serializer.data
                }, status=status.HTTP_201_CREATED)
            
            return Response({
                'message': 'Doctor creation failed',
                'errors': serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)
        
        except Exception as e:
            return Response({
                'message': 'An error occurred while creating doctor',
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def list(self, request, *args, **kwargs):
        """
        List all doctors
        """
        try:
            queryset = self.get_queryset()
            serializer = self.get_serializer(queryset, many=True)
            return Response({
                'message': 'Doctors retrieved successfully',
                'doctors': serializer.data,
                'count': queryset.count()
            }, status=status.HTTP_200_OK)
        
        except Exception as e:
            return Response({
                'message': 'An error occurred while retrieving doctors',
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def retrieve(self, request, *args, **kwargs):
        """
        Retrieve a specific doctor
        """
        try:
            doctor = self.get_object()
            serializer = self.get_serializer(doctor)
            return Response({
                'message': 'Doctor retrieved successfully',
                'doctor': serializer.data
            }, status=status.HTTP_200_OK)
        
        except Doctor.DoesNotExist:
            return Response({
                'message': 'Doctor not found'
            }, status=status.HTTP_404_NOT_FOUND)
        
        except Exception as e:
            return Response({
                'message': 'An error occurred while retrieving doctor',
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def update(self, request, *args, **kwargs):
        """
        Update a doctor
        """
        try:
            partial = kwargs.pop('partial', False)
            doctor = self.get_object()
            serializer = self.get_serializer(doctor, data=request.data, partial=partial)
            
            if serializer.is_valid():
                doctor = serializer.save()
                return Response({
                    'message': 'Doctor updated successfully',
                    'doctor': serializer.data
                }, status=status.HTTP_200_OK)
            
            return Response({
                'message': 'Doctor update failed',
                'errors': serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)
        
        except Doctor.DoesNotExist:
            return Response({
                'message': 'Doctor not found'
            }, status=status.HTTP_404_NOT_FOUND)
        
        except Exception as e:
            return Response({
                'message': 'An error occurred while updating doctor',
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def destroy(self, request, *args, **kwargs):
        """
        Delete a doctor
        """
        try:
            doctor = self.get_object()
            doctor.delete()
            return Response({
                'message': 'Doctor deleted successfully'
            }, status=status.HTTP_204_NO_CONTENT)
        
        except Doctor.DoesNotExist:
            return Response({
                'message': 'Doctor not found'
            }, status=status.HTTP_404_NOT_FOUND)
        
        except Exception as e:
            return Response({
                'message': 'An error occurred while deleting doctor',
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.pagination import LimitOffsetPagination
from datetime import datetime

from apps.sma.serializers.requirement_evaluation_serializer import RequirementEvaluationSerializer
from apps.sma.services.requirement_evaluation_service import RequirementEvaluationService

class RequirementEvaluationViewSet(viewsets.ModelViewSet):
    serializer_class = RequirementEvaluationSerializer
    pagination_class = LimitOffsetPagination

    def get_queryset(self):
        return RequirementEvaluationService.get_all_evaluations()

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            response = self.get_paginated_response(serializer.data)
        else:
            serializer = self.get_serializer(queryset, many=True)
            response = Response(serializer.data)

        response['X-Total-Count'] = RequirementEvaluationService.get_total_count()
        response['Access-Control-Expose-Headers'] = 'X-Total-Count'
        return response

    @action(detail=False, methods=['get'])
    def by_status(self, request):
        status_param = request.query_params.get('status')
        if not status_param:
            return Response({'error': 'status parameter is required'}, status=status.HTTP_400_BAD_REQUEST)
        evaluations = RequirementEvaluationService.get_evaluations_by_status(status_param)
        serializer = self.get_serializer(evaluations, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def by_responsible(self, request):
        responsible_id = request.query_params.get('responsible_id')
        if not responsible_id:
            return Response({'error': 'responsible_id parameter is required'}, status=status.HTTP_400_BAD_REQUEST)
        evaluations = RequirementEvaluationService.get_evaluations_by_responsible(responsible_id)
        serializer = self.get_serializer(evaluations, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def between_dates(self, request):
        start = request.query_params.get('start')
        end = request.query_params.get('end')
        if not start or not end:
            return Response({'error': 'start and end date parameters are required'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            start_date = datetime.strptime(start, '%Y-%m-%d').date()
            end_date = datetime.strptime(end, '%Y-%m-%d').date()
        except ValueError:
            return Response({'error': 'Invalid date format. Use YYYY-MM-DD.'}, status=status.HTTP_400_BAD_REQUEST)

        evaluations = RequirementEvaluationService.get_evaluations_between_dates(start_date, end_date)
        serializer = self.get_serializer(evaluations, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def count_by_category(self, request):
        data = RequirementEvaluationService.get_count_grouped_by_category()
        return Response(data)
    
    
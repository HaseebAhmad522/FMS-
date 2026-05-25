import requests

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class OrderGatewayView(APIView):

    def post(self, request):

        try:

            response = requests.post(
                'http://127.0.0.1:8001/orders/',
                json=request.data
            )

            return Response(
                response.json(),
                status=response.status_code
            )

        except Exception as e:

            return Response(
                {
                    'error': str(e)
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
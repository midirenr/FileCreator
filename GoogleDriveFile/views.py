from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.status import HTTP_201_CREATED

from .serializers import CreateFileSerializer
from GoogleDriveFile.utilities.google_drive_api.file_actions import create_file_in_google_drive


@api_view(['POST'])
def create_file(request):
    serializer = CreateFileSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    name = request.data["name"]
    data = request.data["data"]
    file_id = create_file_in_google_drive(name, data)

    response_data = {
        "file_id": file_id,
        "name": name,
        "data": data
    }
    return Response(response_data, status=HTTP_201_CREATED)

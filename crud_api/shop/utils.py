from rest_framework.response import Response
def custom_response( success=True, data=None, error_message=None, status_code=200):
    return Response({
        "success": success,
        "message":error_message,
        "data":data },
        status=status_code)
from rest_framework.response import Response

class MessageResponse(Response):
    def __init__(self, data=None, message="", status=None, success=True, **kwargs):
        payload = {
            "success": success,
            "message": message,
            "data": data,
        }
        super().__init__(payload, status=status, **kwargs)
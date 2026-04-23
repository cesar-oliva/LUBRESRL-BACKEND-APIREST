class AppError(Exception):
    def __init__(self, message, code="app_error", status=400, details=None, context=None):
        self.message = message
        self.code = code
        self.status = status
        self.details = details or {}
        self.context = context or {}
        super().__init__(message)
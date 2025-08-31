"""
ServerlessKit SDK exceptions
"""

class ServerlessKitError(Exception):
    """Base exception for ServerlessKit SDK"""
    
    def __init__(self, message: str, status_code: int = None, details: dict = None):
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.details = details or {}

class AuthenticationError(ServerlessKitError):
    """Authentication related errors"""
    pass

class BillingError(ServerlessKitError):
    """Billing and usage tracking errors"""
    pass

class ConnectorError(ServerlessKitError):
    """Connector related errors"""
    pass

class RateLimitError(ServerlessKitError):
    """Rate limiting errors"""
    pass

class ValidationError(ServerlessKitError):
    """Input validation errors"""
    pass

class WorkspaceError(ServerlessKitError):
    """Workspace management errors"""
    pass

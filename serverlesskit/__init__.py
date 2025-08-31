"""
ServerlessKit Python SDK

A comprehensive SDK for building multi-tenant SaaS applications with built-in
authentication, billing, analytics, and connector integrations.
"""

__version__ = "1.0.0"
__author__ = "ServerlessKit Team"
__email__ = "support@serverlesskit.com"

from .client import ServerlessKit
from .auth import AuthManager
from .billing import BillingManager  
from .connectors import ConnectorManager
from .workspaces import WorkspaceManager
from .analytics import AnalyticsManager
from .exceptions import (
    ServerlessKitError,
    AuthenticationError,
    BillingError,
    ConnectorError,
    RateLimitError,
    ValidationError
)

__all__ = [
    "ServerlessKit",
    "AuthManager", 
    "BillingManager",
    "ConnectorManager",
    "WorkspaceManager", 
    "AnalyticsManager",
    "ServerlessKitError",
    "AuthenticationError",
    "BillingError",
    "ConnectorError", 
    "RateLimitError",
    "ValidationError"
]

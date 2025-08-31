"""
Main ServerlessKit client class
"""

import requests
from typing import Optional, Dict, Any
from .auth import AuthManager
from .billing import BillingManager
from .connectors import ConnectorManager
from .workspaces import WorkspaceManager
from .analytics import AnalyticsManager
from .exceptions import ServerlessKitError, AuthenticationError

class ServerlessKit:
    """Main ServerlessKit client for accessing all platform features"""
    
    def __init__(
        self,
        api_key: str,
        workspace_id: str,
        base_url: str = "https://api.serverlesskit.com",
        timeout: int = 30,
        retry_attempts: int = 3
    ):
        """
        Initialize ServerlessKit client
        
        Args:
            api_key: Your ServerlessKit API key (starts with sk_)
            workspace_id: Workspace ID (starts with ws_)
            base_url: API base URL (default: https://api.serverlesskit.com)
            timeout: Request timeout in seconds
            retry_attempts: Number of retry attempts for failed requests
        """
        self.api_key = api_key
        self.workspace_id = workspace_id
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout
        self.retry_attempts = retry_attempts
        
        # Validate API key format
        if not api_key.startswith('sk_'):
            raise ValueError("API key must start with 'sk_'")
            
        if not workspace_id.startswith('ws_'):
            raise ValueError("Workspace ID must start with 'ws_'")
        
        # Initialize HTTP session
        self.session = requests.Session()
        self.session.headers.update({
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json',
            'User-Agent': f'ServerlessKit-Python-SDK/{self.__class__.__module__.split(".")[0]}'
        })
        
        # Initialize service managers
        self.auth = AuthManager(self)
        self.billing = BillingManager(self)
        self.connectors = ConnectorManager(self)
        self.workspaces = WorkspaceManager(self)
        self.analytics = AnalyticsManager(self)
    
    def request(
        self, 
        method: str, 
        endpoint: str, 
        data: Optional[Dict[str, Any]] = None,
        params: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Make authenticated request to ServerlessKit API
        
        Args:
            method: HTTP method (GET, POST, PUT, DELETE)
            endpoint: API endpoint (without base URL)
            data: Request body data
            params: URL parameters
        
        Returns:
            Response data as dictionary
            
        Raises:
            ServerlessKitError: API request failed
            AuthenticationError: Authentication failed
        """
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        
        for attempt in range(self.retry_attempts):
            try:
                response = self.session.request(
                    method=method,
                    url=url,
                    json=data,
                    params=params,
                    timeout=self.timeout
                )
                
                # Handle authentication errors
                if response.status_code == 401:
                    raise AuthenticationError("Invalid API key or expired token")
                
                # Handle rate limiting
                if response.status_code == 429:
                    retry_after = int(response.headers.get('Retry-After', 60))
                    raise ServerlessKitError(
                        f"Rate limit exceeded. Retry after {retry_after} seconds",
                        status_code=429
                    )
                
                # Handle other client/server errors
                if response.status_code >= 400:
                    error_data = response.json() if response.headers.get('content-type', '').startswith('application/json') else {}
                    raise ServerlessKitError(
                        error_data.get('message', 'Request failed'),
                        status_code=response.status_code,
                        details=error_data
                    )
                
                return response.json()
                
            except requests.exceptions.Timeout:
                if attempt == self.retry_attempts - 1:
                    raise ServerlessKitError("Request timeout")
                continue
                
            except requests.exceptions.ConnectionError:
                if attempt == self.retry_attempts - 1:
                    raise ServerlessKitError("Connection error")
                continue
    
    def get(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Make GET request"""
        return self.request('GET', endpoint, params=params)
    
    def post(self, endpoint: str, data: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Make POST request"""
        return self.request('POST', endpoint, data=data)
    
    def put(self, endpoint: str, data: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Make PUT request"""
        return self.request('PUT', endpoint, data=data)
    
    def delete(self, endpoint: str) -> Dict[str, Any]:
        """Make DELETE request"""
        return self.request('DELETE', endpoint)
    
    def health_check(self) -> bool:
        """Check if API is accessible and credentials are valid"""
        try:
            response = self.get('/health')
            return response.get('status') == 'healthy'
        except Exception:
            return False

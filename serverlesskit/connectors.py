"""
Connector management and marketplace integration
"""

from typing import Dict, Any, Optional, List
from .exceptions import ConnectorError, ValidationError

class ConnectorManager:
    """Manages connector installations and usage"""
    
    def __init__(self, client):
        self.client = client
        self._connector_cache = {}
    
    def list_available(
        self,
        category: Optional[str] = None,
        verified_only: bool = False
    ) -> List[Dict[str, Any]]:
        """
        List available connectors in marketplace
        
        Args:
            category: Filter by category (payment, communication, etc.)
            verified_only: Only show verified connectors
        
        Returns:
            List of available connectors
        """
        params = {}
        if category:
            params['category'] = category
        if verified_only:
            params['verified'] = 'true'
        
        response = self.client.get('/connectors/available', params=params)
        return response.get('connectors', [])
    
    def list_installed(self) -> List[Dict[str, Any]]:
        """List installed connectors for workspace"""
        response = self.client.get(f'/connectors/installed/{self.client.workspace_id}')
        return response.get('connectors', [])
    
    def install(
        self,
        connector_id: str,
        config: Dict[str, Any],
        version: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Install connector in workspace
        
        Args:
            connector_id: Connector identifier
            config: Connector configuration (credentials, settings)
            version: Specific version to install (default: latest)
        
        Returns:
            Installation result
        """
        data = {
            'connector_id': connector_id,
            'config': config,
            'workspace_id': self.client.workspace_id
        }
        
        if version:
            data['version'] = version
        
        return self.client.post('/connectors/install', data)
    
    def uninstall(self, connector_id: str) -> bool:
        """Uninstall connector from workspace"""
        try:
            self.client.delete(f'/connectors/install/{self.client.workspace_id}/{connector_id}')
            # Clear from cache
            if connector_id in self._connector_cache:
                del self._connector_cache[connector_id]
            return True
        except Exception:
            return False
    
    def get(self, connector_id: str) -> 'ConnectorProxy':
        """
        Get connector proxy for making API calls
        
        Args:
            connector_id: Connector identifier
        
        Returns:
            Connector proxy object
        """
        if connector_id not in self._connector_cache:
            # Verify connector is installed
            installed = self.list_installed()
            if not any(c['id'] == connector_id for c in installed):
                raise ConnectorError(f"Connector {connector_id} is not installed")
            
            self._connector_cache[connector_id] = ConnectorProxy(
                self.client, connector_id
            )
        
        return self._connector_cache[connector_id]
    
    def configure(
        self,
        connector_id: str,
        config: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Update connector configuration"""
        data = {
            'config': config,
            'workspace_id': self.client.workspace_id
        }
        
        return self.client.put(f'/connectors/configure/{connector_id}', data)
    
    def get_usage(
        self,
        connector_id: str,
        start_date: str,
        end_date: str
    ) -> Dict[str, Any]:
        """Get usage statistics for connector"""
        params = {
            'start_date': start_date,
            'end_date': end_date,
            'workspace_id': self.client.workspace_id
        }
        
        return self.client.get(f'/connectors/usage/{connector_id}', params=params)

class ConnectorProxy:
    """Proxy for making calls to specific connector"""
    
    def __init__(self, client, connector_id: str):
        self.client = client
        self.connector_id = connector_id
    
    def call(self, method: str, **kwargs) -> Any:
        """
        Call connector method
        
        Args:
            method: Connector method name
            **kwargs: Method arguments
        
        Returns:
            Method result
        """
        data = {
            'method': method,
            'arguments': kwargs,
            'workspace_id': self.client.workspace_id
        }
        
        return self.client.post(f'/connectors/call/{self.connector_id}', data)
    
    def __getattr__(self, name):
        """Dynamic method calls to connector"""
        def method_proxy(**kwargs):
            return self.call(name, **kwargs)
        return method_proxy

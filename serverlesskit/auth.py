"""
Authentication and user management
"""

from typing import Dict, Any, Optional, List
from .exceptions import AuthenticationError, ValidationError

class AuthManager:
    """Handles user authentication and authorization"""
    
    def __init__(self, client):
        self.client = client
    
    def register(
        self,
        email: str,
        password: str,
        name: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Register new user
        
        Args:
            email: User email address
            password: User password (min 8 characters)
            name: User display name
            metadata: Additional user metadata
        
        Returns:
            User object with ID and details
        """
        if len(password) < 8:
            raise ValidationError("Password must be at least 8 characters")
        
        data = {
            'email': email,
            'password': password,
            'workspace_id': self.client.workspace_id
        }
        
        if name:
            data['name'] = name
        if metadata:
            data['metadata'] = metadata
        
        return self.client.post('/auth/register', data)
    
    def login(self, email: str, password: str) -> Dict[str, Any]:
        """
        Login user and return access token
        
        Args:
            email: User email
            password: User password
        
        Returns:
            Login response with access token and user details
        """
        data = {
            'email': email,
            'password': password,
            'workspace_id': self.client.workspace_id
        }
        
        return self.client.post('/auth/login', data)
    
    def logout(self, user_id: str) -> bool:
        """Logout user and invalidate tokens"""
        try:
            self.client.post(f'/auth/logout', {'user_id': user_id})
            return True
        except Exception:
            return False
    
    def verify_token(self, token: str) -> Dict[str, Any]:
        """Verify JWT token and return claims"""
        return self.client.post('/auth/verify', {'token': token})
    
    def get_user(self, user_id: str) -> Dict[str, Any]:
        """Get user details by ID"""
        return self.client.get(f'/auth/users/{user_id}')
    
    def update_user(self, user_id: str, **kwargs) -> Dict[str, Any]:
        """Update user details"""
        return self.client.put(f'/auth/users/{user_id}', kwargs)
    
    def delete_user(self, user_id: str) -> bool:
        """Delete user account"""
        try:
            self.client.delete(f'/auth/users/{user_id}')
            return True
        except Exception:
            return False
    
    def list_users(
        self, 
        limit: int = 50, 
        offset: int = 0,
        filters: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """List users in workspace"""
        params = {'limit': limit, 'offset': offset}
        if filters:
            params.update(filters)
        
        return self.client.get('/auth/users', params=params)
    
    def create_api_key(
        self, 
        user_id: str,
        name: str,
        permissions: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """Create API key for user"""
        data = {
            'user_id': user_id,
            'name': name,
            'permissions': permissions or []
        }
        
        return self.client.post('/auth/api-keys', data)
    
    def revoke_api_key(self, key_id: str) -> bool:
        """Revoke API key"""
        try:
            self.client.delete(f'/auth/api-keys/{key_id}')
            return True
        except Exception:
            return False

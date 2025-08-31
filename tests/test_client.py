"""
Tests for ServerlessKit client
"""

import pytest
from unittest.mock import Mock, patch
from serverlesskit import ServerlessKit
from serverlesskit.exceptions import AuthenticationError, ValidationError

class TestServerlessKitClient:
    
    def test_client_initialization(self):
        """Test client initialization with valid parameters"""
        sk = ServerlessKit(
            api_key="sk_test_123",
            workspace_id="ws_test_456"
        )
        
        assert sk.api_key == "sk_test_123"
        assert sk.workspace_id == "ws_test_456"
        assert sk.base_url == "https://api.serverlesskit.com"
    
    def test_invalid_api_key_format(self):
        """Test client rejects invalid API key format"""
        with pytest.raises(ValueError):
            ServerlessKit(
                api_key="invalid_key",
                workspace_id="ws_test_456"
            )
    
    def test_invalid_workspace_id_format(self):
        """Test client rejects invalid workspace ID format"""
        with pytest.raises(ValueError):
            ServerlessKit(
                api_key="sk_test_123",
                workspace_id="invalid_workspace"
            )
    
    @patch('requests.Session.request')
    def test_successful_request(self, mock_request):
        """Test successful API request"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"status": "success"}
        mock_request.return_value = mock_response
        
        sk = ServerlessKit("sk_test_123", "ws_test_456")
        result = sk.get('/test')
        
        assert result == {"status": "success"}
        mock_request.assert_called_once()
    
    @patch('requests.Session.request')
    def test_authentication_error(self, mock_request):
        """Test authentication error handling"""
        mock_response = Mock()
        mock_response.status_code = 401
        mock_request.return_value = mock_response
        
        sk = ServerlessKit("sk_test_123", "ws_test_456")
        
        with pytest.raises(AuthenticationError):
            sk.get('/test')
    
    def test_health_check(self):
        """Test health check functionality"""
        sk = ServerlessKit("sk_test_123", "ws_test_456")
        
        with patch.object(sk, 'get') as mock_get:
            mock_get.return_value = {"status": "healthy"}
            assert sk.health_check() is True
            
            mock_get.side_effect = Exception("Connection failed")
            assert sk.health_check() is False

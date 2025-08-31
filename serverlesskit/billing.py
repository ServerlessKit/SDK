"""
Billing and usage tracking
"""

from typing import Dict, Any, Optional, List
from datetime import datetime, date
from decimal import Decimal
from .exceptions import BillingError, ValidationError

class BillingManager:
    """Handles billing, usage tracking, and subscription management"""
    
    def __init__(self, client):
        self.client = client
    
    def track_usage(
        self,
        metric: str,
        quantity: int,
        user_id: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None
    ) -> bool:
        """
        Track usage event for billing
        
        Args:
            metric: Usage metric name (e.g., 'api_calls', 'storage_gb')
            quantity: Usage quantity
            user_id: User ID for attribution
            metadata: Additional usage metadata
        
        Returns:
            True if usage was tracked successfully
        """
        data = {
            'metric': metric,
            'quantity': quantity,
            'workspace_id': self.client.workspace_id,
            'timestamp': datetime.utcnow().isoformat()
        }
        
        if user_id:
            data['user_id'] = user_id
        if metadata:
            data['metadata'] = metadata
        
        try:
            self.client.post('/billing/usage', data)
            return True
        except Exception as e:
            raise BillingError(f"Failed to track usage: {str(e)}")
    
    def get_usage(
        self,
        start_date: date,
        end_date: date,
        metrics: Optional[List[str]] = None,
        user_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Get usage metrics for date range
        
        Args:
            start_date: Start date for usage period
            end_date: End date for usage period
            metrics: List of metrics to retrieve
            user_id: Filter by specific user
        
        Returns:
            Usage data aggregated by metric
        """
        params = {
            'start_date': start_date.isoformat(),
            'end_date': end_date.isoformat(),
            'workspace_id': self.client.workspace_id
        }
        
        if metrics:
            params['metrics'] = ','.join(metrics)
        if user_id:
            params['user_id'] = user_id
        
        return self.client.get('/billing/usage', params=params)
    
    def create_subscription(
        self,
        plan_id: str,
        customer_email: str,
        trial_days: Optional[int] = None,
        metadata: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """Create new subscription"""
        data = {
            'plan_id': plan_id,
            'customer_email': customer_email,
            'workspace_id': self.client.workspace_id
        }
        
        if trial_days:
            data['trial_days'] = trial_days
        if metadata:
            data['metadata'] = metadata
        
        return self.client.post('/billing/subscriptions', data)
    
    def get_subscription(self, subscription_id: str) -> Dict[str, Any]:
        """Get subscription details"""
        return self.client.get(f'/billing/subscriptions/{subscription_id}')
    
    def update_subscription(
        self,
        subscription_id: str,
        **kwargs
    ) -> Dict[str, Any]:
        """Update subscription"""
        return self.client.put(f'/billing/subscriptions/{subscription_id}', kwargs)
    
    def cancel_subscription(self, subscription_id: str) -> Dict[str, Any]:
        """Cancel subscription"""
        return self.client.delete(f'/billing/subscriptions/{subscription_id}')
    
    def get_invoices(
        self,
        limit: int = 50,
        offset: int = 0
    ) -> Dict[str, Any]:
        """Get invoices for workspace"""
        params = {
            'limit': limit,
            'offset': offset,
            'workspace_id': self.client.workspace_id
        }
        
        return self.client.get('/billing/invoices', params=params)
    
    def get_billing_summary(self) -> Dict[str, Any]:
        """Get billing summary for current period"""
        return self.client.get(f'/billing/summary/{self.client.workspace_id}')
    
    def get_cost_projection(self, days_ahead: int = 30) -> Dict[str, Any]:
        """Get cost projection based on current usage"""
        params = {'days_ahead': days_ahead}
        return self.client.get(f'/billing/projection/{self.client.workspace_id}', params=params)

"""
Basic usage examples for ServerlessKit Python SDK
"""

from serverlesskit import ServerlessKit
from datetime import date, timedelta

# Initialize client
sk = ServerlessKit(
    api_key="sk_test_your_api_key",
    workspace_id="ws_your_workspace_id"
)

def user_management_example():
    """Example of user management features"""
    
    # Register new user
    user = sk.auth.register(
        email="john@example.com",
        password="secure_password123",
        name="John Doe",
        metadata={"plan": "starter", "source": "website"}
    )
    print(f"Created user: {user['id']}")
    
    # Login user
    login_result = sk.auth.login("john@example.com", "secure_password123")
    access_token = login_result['access_token']
    print(f"User logged in with token: {access_token[:20]}...")
    
    # Get user details
    user_details = sk.auth.get_user(user['id'])
    print(f"User: {user_details['name']} - {user_details['email']}")

def billing_example():
    """Example of billing and usage tracking"""
    
    # Track various usage metrics
    sk.billing.track_usage("api_calls", 10, user_id="user_123")
    sk.billing.track_usage("storage_gb", 2.5, user_id="user_123")
    sk.billing.track_usage("bandwidth_gb", 1.2, user_id="user_123")
    
    # Get usage for current month
    start_date = date.today().replace(day=1)
    end_date = date.today()
    
    usage = sk.billing.get_usage(
        start_date=start_date,
        end_date=end_date,
        metrics=["api_calls", "storage_gb"]
    )
    
    print(f"Current usage: {usage}")
    
    # Get billing summary
    billing_summary = sk.billing.get_billing_summary()
    print(f"Billing summary: ${billing_summary['current_amount']}")

def connector_example():
    """Example of using connectors"""
    
    # List available connectors
    available_connectors = sk.connectors.list_available(category="payment")
    print(f"Available payment connectors: {len(available_connectors)}")
    
    # Install Stripe connector (example)
    installation_result = sk.connectors.install(
        connector_id="stripe",
        config={
            "api_key": "sk_test_stripe_key",
            "webhook_secret": "whsec_test_secret"
        }
    )
    print(f"Stripe connector installed: {installation_result['status']}")
    
    # Use Stripe connector
    stripe = sk.connectors.get("stripe")
    
    # Create customer
    customer = stripe.create_customer(
        email="customer@example.com",
        name="Jane Customer"
    )
    print(f"Created customer: {customer['id']}")
    
    # Create payment intent
    payment_intent = stripe.create_payment_intent(
        amount=2000,  # $20.00
        currency="usd",
        customer_id=customer['id']
    )
    print(f"Payment intent: {payment_intent['id']}")

def analytics_example():
    """Example of analytics features"""
    
    # Get workspace analytics
    analytics = sk.analytics.get_dashboard_data(
        period="last_30_days"
    )
    
    print(f"Active users: {analytics['active_users']}")
    print(f"API calls: {analytics['api_calls']}")
    print(f"Revenue: ${analytics['revenue']}")
    
    # Track custom events
    sk.analytics.track_event(
        event_name="user_signup",
        user_id="user_123",
        properties={
            "plan": "pro",
            "source": "organic",
            "trial": True
        }
    )

if __name__ == "__main__":
    try:
        # Test connection
        if sk.health_check():
            print("✅ Connected to ServerlessKit API")
            
            # Run examples
            user_management_example()
            billing_example() 
            connector_example()
            analytics_example()
            
        else:
            print("❌ Failed to connect to ServerlessKit API")
            
    except Exception as e:
        print(f"Error: {e}")

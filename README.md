# ServerlessKit Python SDK

Official Python SDK for ServerlessKit - Build multi-tenant SaaS applications in minutes.

[![PyPI version](https://badge.fury.io/py/serverlesskit.svg)](https://badge.fury.io/py/serverlesskit)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://python.org)
[![Coverage](https://img.shields.io/badge/coverage-95%25-green.svg)](https://coverage.readthedocs.io)

## Quick Start

```bash
pip install serverlesskit
```

```python
from serverlesskit import ServerlessKit

# Initialize client
sk = ServerlessKit(
    api_key="sk_...",
    workspace_id="ws_..."
)

# Authenticate users
user = sk.auth.register("user@example.com", "password")
token = sk.auth.login("user@example.com", "password")

# Track usage for billing
sk.billing.track_usage("api_calls", 1, user_id=user.id)

# Use connectors
stripe = sk.connectors.get("stripe")
payment = stripe.create_payment_intent(amount=1000, currency="usd")
```

## Features

- **Authentication & Authorization** - Complete user management with RBAC
- **Multi-tenant Architecture** - Workspace isolation and tenant management
- **Usage-based Billing** - Automatic tracking with Stripe integration
- **Connector Ecosystem** - 50+ pre-built integrations
- **Real-time Analytics** - Built-in metrics and monitoring
- **BYOC Support** - Deploy on your own AWS infrastructure

## Installation

```bash
# Production
pip install serverlesskit

# Development
pip install serverlesskit[dev]

# With all optional dependencies
pip install serverlesskit[all]
```

## Documentation

- [API Reference](https://docs.serverlesskit.com/sdk/python)
- [Getting Started](https://docs.serverlesskit.com/getting-started)
- [Examples](https://github.com/ServerlessKit/examples)
- [Connector Development](https://docs.serverlesskit.com/connectors)

## License

MIT License - see [LICENSE](LICENSE) for details.

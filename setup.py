from setuptools import setup, find_packages
import os

# Read README for long description
with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

# Read version from __init__.py
version = {}
with open("serverlesskit/__init__.py") as fp:
    exec(fp.read(), version)

# Base requirements
install_requires = [
    "requests>=2.25.0",
    "python-dateutil>=2.8.0",
]

# Optional dependencies
extras_require = {
    'dev': [
        'pytest>=6.0.0',
        'pytest-cov>=2.10.0',
        'black>=21.0.0',
        'isort>=5.0.0',
        'mypy>=0.800',
        'flake8>=3.8.0',
    ],
    'async': [
        'aiohttp>=3.7.0',
        'asyncio-throttle>=1.0.0',
    ],
    'all': [
        'aiohttp>=3.7.0',
        'asyncio-throttle>=1.0.0',
        'pytest>=6.0.0',
        'pytest-cov>=2.10.0',
    ]
}

setup(
    name="serverlesskit",
    version=version['__version__'],
    author="ServerlessKit Team",
    author_email="support@serverlesskit.com",
    description="Official Python SDK for ServerlessKit - Build multi-tenant SaaS applications",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/ServerlessKit/SDK",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Internet :: WWW/HTTP",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Office/Business",
    ],
    python_requires=">=3.8",
    install_requires=install_requires,
    extras_require=extras_require,
    keywords="serverlesskit saas multi-tenant billing authentication connectors",
    project_urls={
        "Bug Reports": "https://github.com/ServerlessKit/SDK/issues",
        "Source": "https://github.com/ServerlessKit/SDK",
        "Documentation": "https://docs.serverlesskit.com/sdk/python",
    },
)

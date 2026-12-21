# backend/app/services/

* [__init__.py](/files/backend/app/services/__init__.py.md) - Marks the services directory as a Python package.
* [auth.py](/files/backend/app/services/auth.py.md) - Provides password hashing, access and refresh token management, user lookup and creation, password-reset token handling, and user activity updates.
* [bedrock.py](/files/backend/app/services/bedrock.py.md) - Provides PII screening and Bedrock-based assistance for interpreting healthcare search queries.
* [metrics.py](/files/backend/app/services/metrics.py.md) - Emits search, result-click, and Bedrock-call metrics to CloudWatch in production or logs them in test mode, and provides a timer for search latency.
* [personalization.py](/files/backend/app/services/personalization.py.md) - Reads consent and preference data, classifies user personas, builds personalized recommendations and home content, and processes events related to…
* [search.py](/files/backend/app/services/search.py.md) - Implements health-care search across doctors, specialties, services, packages, blogs, and videos, including query expansion, result metrics, and click…

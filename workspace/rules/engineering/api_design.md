# REST API Design Guidelines
Summary: Standards for designing, versioning, and documenting internal and external REST APIs.

## Rules
1. Always version APIs in the URL path (e.g., `/api/v1/users`).
2. Use plural nouns for resources (`/orders`, `/products`), never verbs (`/getOrders`).
3. Return standard HTTP status codes: 200 OK, 201 Created, 400 Bad Request, 401 Unauthorized, 404 Not Found, 500 Internal Server Error.
4. All list endpoints MUST support pagination using `limit` and `offset` query parameters with a default `limit=20` and max `limit=100`.
5. Use `snake_case` for all JSON request and response keys.
6. Every error response must return JSON with `error_code`, `message`, and `request_id`.
7. Never expose internal database stack traces in API responses.

import logging
from uuid import uuid4

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request


class RequestContextMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        request_id = request.headers.get("x-request-id", str(uuid4()))
        request.state.request_id = request_id

        logger = logging.getLogger("app.request")
        logger.info("request_started", extra={"request_id": request_id})

        response = await call_next(request)
        response.headers["x-request-id"] = request_id

        logger.info("request_completed", extra={"request_id": request_id})
        return response

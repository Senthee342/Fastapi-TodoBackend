import logging
import time

from starlette.middleware.base import BaseHTTPMiddleware

logger = logging.getLogger("uvicorn.error")

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        start = time.time()
        response = await call_next(request)
        took_ms = (time.time() - start) * 1000
        logger.info(
            f"{request.method} {request.url.path} - {response.status_code} - {took_ms:.2f} ms"
        ) 
        return response
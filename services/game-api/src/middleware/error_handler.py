"""Global error handling middleware for FastAPI."""
from fastapi import Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
import logging

logger = logging.getLogger(__name__)


class ErrorResponse:
    """Standard error response structure."""

    @staticmethod
    def create(
        error_type: str,
        message: str,
        details: dict = None,
        status_code: int = 500
    ) -> dict:
        """
        Create standardized error response.

        Args:
            error_type: Type of error (e.g., "ValidationError", "AuthenticationError")
            message: Human-readable error message
            details: Additional error details
            status_code: HTTP status code

        Returns:
            Error response dictionary
        """
        response = {
            "error": {
                "type": error_type,
                "message": message,
                "status_code": status_code
            }
        }

        if details:
            response["error"]["details"] = details

        return response


async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """
    Handle Pydantic validation errors.

    Returns structured error response with validation details.
    """
    logger.warning(f"Validation error on {request.url.path}: {exc.errors()}")

    # Extract validation errors
    errors = []
    for error in exc.errors():
        errors.append({
            "field": ".".join(str(loc) for loc in error["loc"]),
            "message": error["msg"],
            "type": error["type"]
        })

    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content=ErrorResponse.create(
            error_type="ValidationError",
            message="Request validation failed",
            details={"validation_errors": errors},
            status_code=422
        )
    )


async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    """
    Handle HTTP exceptions.

    Returns structured error response for HTTP errors.
    """
    logger.info(f"HTTP {exc.status_code} on {request.url.path}: {exc.detail}")

    # Map status codes to error types
    error_types = {
        400: "BadRequest",
        401: "Unauthorized",
        403: "Forbidden",
        404: "NotFound",
        409: "Conflict",
        429: "TooManyRequests",
        500: "InternalServerError",
        503: "ServiceUnavailable"
    }

    error_type = error_types.get(exc.status_code, "HTTPError")

    return JSONResponse(
        status_code=exc.status_code,
        content=ErrorResponse.create(
            error_type=error_type,
            message=exc.detail,
            status_code=exc.status_code
        ),
        headers=getattr(exc, "headers", None)
    )


async def general_exception_handler(request: Request, exc: Exception):
    """
    Handle uncaught exceptions.

    Logs full stack trace and returns generic error response.
    """
    logger.error(
        f"Unhandled exception on {request.url.path}",
        exc_info=True,
        extra={
            "method": request.method,
            "url": str(request.url),
            "client": request.client.host if request.client else None
        }
    )

    # Don't expose internal error details in production
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content=ErrorResponse.create(
            error_type="InternalServerError",
            message="An internal server error occurred. Please try again later.",
            status_code=500
        )
    )


def register_exception_handlers(app):
    """
    Register all exception handlers with FastAPI app.

    Args:
        app: FastAPI application instance
    """
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(StarletteHTTPException, http_exception_handler)
    app.add_exception_handler(Exception, general_exception_handler)

    logger.info("✅ Exception handlers registered")

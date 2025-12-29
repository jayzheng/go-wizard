"""Logging configuration with structured logging and request IDs."""
import logging
import sys
import json
from datetime import datetime
from typing import Optional
import uuid
from contextvars import ContextVar

# Context variable for request ID (thread-safe)
request_id_var: ContextVar[Optional[str]] = ContextVar('request_id', default=None)


class StructuredFormatter(logging.Formatter):
    """JSON formatter for structured logging."""

    def format(self, record: logging.LogRecord) -> str:
        """
        Format log record as JSON.

        Args:
            record: Log record

        Returns:
            JSON-formatted log string
        """
        log_data = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno
        }

        # Add request ID if available
        request_id = request_id_var.get()
        if request_id:
            log_data["request_id"] = request_id

        # Add extra fields if present
        if hasattr(record, 'extra'):
            log_data["extra"] = record.extra

        # Add exception info if present
        if record.exc_info:
            log_data["exception"] = self.formatException(record.exc_info)

        return json.dumps(log_data)


class ColoredFormatter(logging.Formatter):
    """Colored formatter for development console output."""

    # ANSI color codes
    COLORS = {
        'DEBUG': '\033[36m',      # Cyan
        'INFO': '\033[32m',       # Green
        'WARNING': '\033[33m',    # Yellow
        'ERROR': '\033[31m',      # Red
        'CRITICAL': '\033[35m',   # Magenta
        'RESET': '\033[0m'        # Reset
    }

    def format(self, record: logging.LogRecord) -> str:
        """
        Format log record with colors.

        Args:
            record: Log record

        Returns:
            Colored log string
        """
        color = self.COLORS.get(record.levelname, self.COLORS['RESET'])
        reset = self.COLORS['RESET']

        # Format: [TIMESTAMP] LEVEL - logger - message
        formatted = (
            f"{color}[{datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')}] "
            f"{record.levelname:8s}{reset} - "
            f"{record.name} - "
            f"{record.getMessage()}"
        )

        # Add request ID if available
        request_id = request_id_var.get()
        if request_id:
            formatted += f" [request_id={request_id}]"

        return formatted


def configure_logging(
    log_level: str = "INFO",
    structured: bool = False
) -> None:
    """
    Configure application logging.

    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        structured: Use structured JSON logging if True, colored logs if False
    """
    # Create root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, log_level.upper()))

    # Remove existing handlers
    root_logger.handlers.clear()

    # Create console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(getattr(logging, log_level.upper()))

    # Set formatter based on environment
    if structured:
        formatter = StructuredFormatter()
    else:
        formatter = ColoredFormatter()

    console_handler.setFormatter(formatter)
    root_logger.addHandler(console_handler)

    # Suppress noisy loggers
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)
    logging.getLogger("motor").setLevel(logging.WARNING)

    logging.info(f"✅ Logging configured (level={log_level}, structured={structured})")


def get_request_id() -> str:
    """
    Get current request ID or generate new one.

    Returns:
        Request ID string
    """
    request_id = request_id_var.get()
    if request_id is None:
        request_id = str(uuid.uuid4())
        request_id_var.set(request_id)
    return request_id


def set_request_id(request_id: str) -> None:
    """
    Set request ID for current context.

    Args:
        request_id: Request ID to set
    """
    request_id_var.set(request_id)


def clear_request_id() -> None:
    """Clear request ID from current context."""
    request_id_var.set(None)


# Middleware to add request IDs
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.responses import Response


class RequestIDMiddleware(BaseHTTPMiddleware):
    """Middleware to add request ID to all requests."""

    async def dispatch(
        self, request: Request, call_next: RequestResponseEndpoint
    ) -> Response:
        """
        Add request ID to request and response.

        Args:
            request: Incoming request
            call_next: Next middleware/endpoint

        Returns:
            Response with X-Request-ID header
        """
        # Generate or get request ID from header
        request_id = request.headers.get("X-Request-ID") or str(uuid.uuid4())

        # Set in context for logging
        set_request_id(request_id)

        # Process request
        response = await call_next(request)

        # Add to response header
        response.headers["X-Request-ID"] = request_id

        # Clear context
        clear_request_id()

        return response

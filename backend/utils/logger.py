"""
Logging configuration for the complaint management system.
Provides structured logging for debugging and monitoring.
"""

import logging
import logging.handlers
import os
from datetime import datetime

# Create logs directory if it doesn't exist
LOG_DIR = os.path.join(os.path.dirname(__file__), '../logs')
os.makedirs(LOG_DIR, exist_ok=True)

# Configure logging format
LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
DATE_FORMAT = '%Y-%m-%d %H:%M:%S'


def get_logger(name: str) -> logging.Logger:
    """
    Get a configured logger instance.
    
    Args:
        name: Logger name (typically __name__)
    
    Returns:
        Configured logger instance
    """
    logger = logging.getLogger(name)
    
    # Only configure if not already configured
    if not logger.handlers:
        logger.setLevel(logging.DEBUG)
        
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        console_formatter = logging.Formatter(LOG_FORMAT, datefmt=DATE_FORMAT)
        console_handler.setFormatter(console_formatter)
        logger.addHandler(console_handler)
        
        # File handler - rotates when file reaches 10MB
        log_file = os.path.join(LOG_DIR, f'{name.replace(".", "_")}.log')
        file_handler = logging.handlers.RotatingFileHandler(
            log_file,
            maxBytes=10*1024*1024,  # 10MB
            backupCount=5
        )
        file_handler.setLevel(logging.DEBUG)
        file_formatter = logging.Formatter(LOG_FORMAT, datefmt=DATE_FORMAT)
        file_handler.setFormatter(file_formatter)
        logger.addHandler(file_handler)
    
    return logger


class AuditLogger:
    """Audit logging for compliance tracking."""
    
    @staticmethod
    def log_complaint_created(complaint_id: str, user_id: str, data: dict):
        """Log complaint creation."""
        logger = get_logger('audit')
        logger.info(f"Complaint created: ID={complaint_id}, User={user_id}, Type={data.get('complaint_type')}")
    
    @staticmethod
    def log_complaint_updated(complaint_id: str, user_id: str, changes: dict):
        """Log complaint update."""
        logger = get_logger('audit')
        logger.info(f"Complaint updated: ID={complaint_id}, User={user_id}, Changes={list(changes.keys())}")
    
    @staticmethod
    def log_ai_assessment(complaint_id: str, risk_level: str, confidence: float):
        """Log AI assessment."""
        logger = get_logger('audit')
        logger.info(f"AI Assessment: Complaint={complaint_id}, RiskLevel={risk_level}, Confidence={confidence}")
    
    @staticmethod
    def log_error(error_type: str, error_message: str, context: dict = None):
        """Log system errors."""
        logger = get_logger('error')
        context_str = str(context) if context else ""
        logger.error(f"{error_type}: {error_message} {context_str}")

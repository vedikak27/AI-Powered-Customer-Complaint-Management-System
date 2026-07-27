"""
Helper functions and utilities for the complaint management system.
"""

import uuid
from datetime import datetime, timedelta
from typing import Optional, Dict, Any
import json


class IDGenerator:
    """Generate standardized IDs for complaints."""
    
    @staticmethod
    def generate_complaint_id() -> str:
        """Generate unique complaint ID in format: COMP-YYYY-XXXXX."""
        now = datetime.now()
        year = now.year
        random_suffix = str(uuid.uuid4().int)[:5]
        return f"COMP-{year}-{random_suffix}"
    
    @staticmethod
    def generate_assessment_id() -> str:
        """Generate unique assessment ID."""
        return f"RISK-{uuid.uuid4().hex[:8].upper()}"
    
    @staticmethod
    def generate_unique_filename() -> str:
        """Generate unique filename for uploads."""
        return f"{datetime.now().timestamp()}_{uuid.uuid4().hex[:8]}"


class DateTimeHelper:
    """Date and time utilities."""
    
    @staticmethod
    def get_current_timestamp() -> str:
        """Get current timestamp in ISO format."""
        return datetime.now().isoformat()
    
    @staticmethod
    def parse_date(date_string: str) -> Optional[datetime]:
        """Parse date string to datetime object."""
        formats = [
            "%Y-%m-%d",
            "%Y-%m-%d %H:%M:%S",
            "%d/%m/%Y",
            "%m/%d/%Y"
        ]
        
        for fmt in formats:
            try:
                return datetime.strptime(date_string, fmt)
            except ValueError:
                continue
        return None
    
    @staticmethod
    def days_since(date_obj: datetime) -> int:
        """Calculate days since given date."""
        return (datetime.now() - date_obj).days


class ResponseFormatter:
    """Format API responses consistently."""
    
    @staticmethod
    def success(data: Any = None, message: str = "Success", status_code: int = 200):
        """Format successful response."""
        return {
            "status": "success",
            "message": message,
            "data": data,
            "timestamp": datetime.now().isoformat(),
            "code": status_code
        }
    
    @staticmethod
    def error(message: str, error_code: str = "ERROR", status_code: int = 400, details: Dict = None):
        """Format error response."""
        return {
            "status": "error",
            "message": message,
            "code": status_code,
            "error_code": error_code,
            "details": details or {},
            "timestamp": datetime.now().isoformat()
        }
    
    @staticmethod
    def paginated(items: list, total: int, page: int, page_size: int):
        """Format paginated response."""
        total_pages = (total + page_size - 1) // page_size
        return {
            "items": items,
            "pagination": {
                "current_page": page,
                "page_size": page_size,
                "total_items": total,
                "total_pages": total_pages,
                "has_next": page < total_pages,
                "has_prev": page > 1
            }
        }


class RiskLevelHelper:
    """Helper functions for risk level calculations."""
    
    # Risk thresholds
    CRITICAL_THRESHOLD = 80
    HIGH_THRESHOLD = 60
    MEDIUM_THRESHOLD = 40
    
    RISK_COLORS = {
        "Critical": "#EF4444",  # Red
        "High": "#F97316",      # Orange
        "Medium": "#EAB308",    # Yellow
        "Low": "#22C55E"        # Green
    }
    
    @staticmethod
    def score_to_level(score: float) -> str:
        """Convert numerical score to risk level."""
        if score >= RiskLevelHelper.CRITICAL_THRESHOLD:
            return "Critical"
        elif score >= RiskLevelHelper.HIGH_THRESHOLD:
            return "High"
        elif score >= RiskLevelHelper.MEDIUM_THRESHOLD:
            return "Medium"
        else:
            return "Low"
    
    @staticmethod
    def get_color_for_level(risk_level: str) -> str:
        """Get UI color for risk level."""
        return RiskLevelHelper.RISK_COLORS.get(risk_level, "#6B7280")
    
    @staticmethod
    def get_icon_for_level(risk_level: str) -> str:
        """Get icon name for risk level."""
        icons = {
            "Critical": "alert-circle",
            "High": "alert-triangle",
            "Medium": "info",
            "Low": "check-circle"
        }
        return icons.get(risk_level, "help-circle")


class DataExtractor:
    """Extract structured data from text."""
    
    @staticmethod
    def extract_json_from_text(text: str) -> Optional[Dict]:
        """Extract JSON from text, handling markdown code blocks."""
        # Try direct JSON parsing
        try:
            return json.loads(text)
        except:
            pass
        
        # Try extracting from markdown code blocks
        import re
        
        # Look for ```json ... ```
        json_match = re.search(r'```json\s*(.*?)\s*```', text, re.DOTALL)
        if json_match:
            try:
                return json.loads(json_match.group(1))
            except:
                pass
        
        # Look for any JSON-like structure
        json_match = re.search(r'\{.*\}', text, re.DOTALL)
        if json_match:
            try:
                return json.loads(json_match.group(0))
            except:
                pass
        
        return None
    
    @staticmethod
    def extract_key_phrases(text: str, keywords: list) -> list:
        """Extract keywords from text (case-insensitive)."""
        text_lower = text.lower()
        found = []
        for keyword in keywords:
            if keyword.lower() in text_lower:
                found.append(keyword)
        return found


class CacheHelper:
    """Cache management utilities."""
    
    @staticmethod
    def get_cache_key(prefix: str, identifier: str) -> str:
        """Generate cache key."""
        return f"{prefix}:{identifier}"
    
    @staticmethod
    def is_cache_expired(cached_time: datetime, ttl_seconds: int) -> bool:
        """Check if cache has expired."""
        return (datetime.now() - cached_time).total_seconds() > ttl_seconds

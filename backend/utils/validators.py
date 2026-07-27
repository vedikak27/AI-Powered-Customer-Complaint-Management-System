"""
Validators for complaint data and inputs.
Ensures data quality before processing and database storage.
"""

from typing import Optional, List
import re
from datetime import datetime


class ComplaintValidator:
    """Validates complaint data according to pharmaceutical industry standards."""

    # Valid complaint types in QMS
    VALID_COMPLAINT_TYPES = [
        "Safety",
        "Quality",
        "Efficacy",
        "Packaging",
        "Labeling",
        "Other"
    ]

    # Valid statuses
    VALID_STATUSES = [
        "Open",
        "Under Investigation",
        "Resolved",
        "Closed",
        "On Hold"
    ]

    # Valid severity levels
    VALID_SEVERITY_LEVELS = [
        "Critical",
        "High",
        "Medium",
        "Low"
    ]

    @staticmethod
    def validate_complaint_type(complaint_type: str) -> bool:
        """Validate complaint type is in approved list."""
        return complaint_type in ComplaintValidator.VALID_COMPLAINT_TYPES

    @staticmethod
    def validate_email(email: str) -> bool:
        """Validate email format."""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None

    @staticmethod
    def validate_phone(phone: str) -> bool:
        """Validate phone number format."""
        # Remove common separators
        cleaned = re.sub(r'[\s\-\(\)\.]+', '', phone)
        # Check if it's 10-15 digits
        return re.match(r'^\d{10,15}$', cleaned) is not None

    @staticmethod
    def validate_complaint_data(data: dict) -> tuple[bool, List[str]]:
        """
        Validate complete complaint data.
        Returns: (is_valid: bool, errors: List[str])
        """
        errors = []

        # Check required fields
        required_fields = [
            'complaint_type',
            'product_name',
            'customer_name',
            'description'
        ]

        for field in required_fields:
            if field not in data or not data[field]:
                errors.append(f"Missing required field: {field}")

        # Validate complaint type
        if 'complaint_type' in data:
            if not ComplaintValidator.validate_complaint_type(data['complaint_type']):
                errors.append(
                    f"Invalid complaint type. Must be one of: {', '.join(ComplaintValidator.VALID_COMPLAINT_TYPES)}"
                )

        # Validate email if provided
        if 'customer_email' in data and data['customer_email']:
            if not ComplaintValidator.validate_email(data['customer_email']):
                errors.append("Invalid email format")

        # Validate phone if provided
        if 'customer_phone' in data and data['customer_phone']:
            if not ComplaintValidator.validate_phone(data['customer_phone']):
                errors.append("Invalid phone number format")

        # Check description length
        if 'description' in data:
            if len(data['description']) < 10:
                errors.append("Description must be at least 10 characters")
            if len(data['description']) > 5000:
                errors.append("Description must not exceed 5000 characters")

        # Validate status if provided
        if 'status' in data and data['status']:
            if data['status'] not in ComplaintValidator.VALID_STATUSES:
                errors.append(f"Invalid status. Must be one of: {', '.join(ComplaintValidator.VALID_STATUSES)}")

        return len(errors) == 0, errors

    @staticmethod
    def sanitize_text(text: str) -> str:
        """Remove potentially harmful characters while preserving data."""
        if not text:
            return ""
        # Remove control characters but keep newlines and tabs
        text = ''.join(char for char in text if ord(char) >= 32 or char in '\n\t\r')
        # Limit to reasonable length
        return text[:5000]


class PDFValidator:
    """Validates extracted PDF data."""

    @staticmethod
    def validate_extracted_data(extracted_data: dict) -> tuple[bool, List[str]]:
        """
        Validate data extracted from PDF.
        Returns: (is_valid: bool, errors: List[str])
        """
        errors = []

        # Check if any data was extracted
        if not extracted_data or not any(extracted_data.values()):
            errors.append("No data could be extracted from PDF")

        # Validate extracted fields
        if 'text' in extracted_data and extracted_data['text']:
            if len(extracted_data['text']) < 20:
                errors.append("Extracted text is too short to be meaningful")

        return len(errors) == 0, errors


class RiskAssessmentValidator:
    """Validates risk assessment data."""

    @staticmethod
    def validate_risk_level(risk_level: str) -> bool:
        """Validate risk level is one of the approved values."""
        valid_levels = ["Critical", "High", "Medium", "Low"]
        return risk_level in valid_levels

    @staticmethod
    def validate_assessment_data(data: dict) -> tuple[bool, List[str]]:
        """
        Validate risk assessment data.
        Returns: (is_valid: bool, errors: List[str])
        """
        errors = []

        if 'risk_level' in data:
            if not RiskAssessmentValidator.validate_risk_level(data['risk_level']):
                errors.append("Invalid risk level")

        if 'confidence_score' in data:
            score = data['confidence_score']
            if not isinstance(score, (int, float)) or score < 0 or score > 100:
                errors.append("Confidence score must be between 0 and 100")

        return len(errors) == 0, errors

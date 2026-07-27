"""
PDF parsing service for extracting complaint data from PDF documents
"""
import PyPDF2
from typing import Dict, Any, Optional
import re
from datetime import datetime

class PDFComplaintParser:
    """Parser for extracting complaint information from PDF documents"""
    
    def __init__(self):
        self.extracted_fields = {}
    
    def parse_pdf(self, file_path: str) -> Dict[str, Any]:
        """
        Parse a PDF file and extract complaint information
        
        Args:
            file_path: Path to the PDF file
            
        Returns:
            Dictionary with extracted complaint data
        """
        try:
            text_content = self._extract_text_from_pdf(file_path)
            extracted_data = self._extract_fields(text_content)
            
            return {
                "success": True,
                "extracted_data": extracted_data,
                "confidence_score": self._calculate_confidence(extracted_data),
                "raw_text": text_content[:500]  # First 500 chars for reference
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "extracted_data": {}
            }
    
    def _extract_text_from_pdf(self, file_path: str) -> str:
        """Extract text content from PDF"""
        text = ""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page_num in range(len(pdf_reader.pages)):
                    page = pdf_reader.pages[page_num]
                    text += page.extract_text()
            return text
        except Exception as e:
            raise Exception(f"Failed to extract text from PDF: {str(e)}")
    
    def _extract_fields(self, text: str) -> Dict[str, Any]:
        """Extract structured fields from text content"""
        extracted = {
            "complaint_type": self._extract_complaint_type(text),
            "product_name": self._extract_product_name(text),
            "batch_lot_number": self._extract_batch_number(text),
            "product_code": self._extract_product_code(text),
            "customer_name": self._extract_customer_name(text),
            "customer_email": self._extract_email(text),
            "customer_phone": self._extract_phone(text),
            "customer_location": self._extract_location(text),
            "description": self._extract_description(text),
            "detailed_description": self._extract_detailed_description(text),
            "date_reported": self._extract_date(text),
            "issue_location": self._extract_issue_location(text)
        }
        
        return extracted
    
    def _extract_complaint_type(self, text: str) -> str:
        """Extract complaint type"""
        complaint_types = [
            "product quality", "safety", "efficacy", "documentation",
            "packaging", "labeling", "adverse event", "defect",
            "contamination", "performance", "stability"
        ]
        
        text_lower = text.lower()
        for ctype in complaint_types:
            if ctype in text_lower:
                return ctype.title()
        
        return "General Complaint"
    
    def _extract_product_name(self, text: str) -> str:
        """Extract product name"""
        # Look for common pharmaceutical product patterns
        patterns = [
            r"product[:\s]+([A-Za-z0-9\-\s]+)",
            r"product\s+name[:\s]+([A-Za-z0-9\-\s]+)",
            r"medication[:\s]+([A-Za-z0-9\-\s]+)",
            r"drug[:\s]+([A-Za-z0-9\-\s]+)"
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        
        return "Not specified"
    
    def _extract_batch_number(self, text: str) -> str:
        """Extract batch or lot number"""
        patterns = [
            r"batch[:\s]+([A-Za-z0-9\-]+)",
            r"lot[:\s]+([A-Za-z0-9\-]+)",
            r"lot number[:\s]+([A-Za-z0-9\-]+)",
            r"batch number[:\s]+([A-Za-z0-9\-]+)"
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        
        return None
    
    def _extract_product_code(self, text: str) -> str:
        """Extract product code"""
        patterns = [
            r"product code[:\s]+([A-Za-z0-9\-]+)",
            r"code[:\s]+([A-Za-z0-9\-]+)",
            r"sku[:\s]+([A-Za-z0-9\-]+)"
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        
        return None
    
    def _extract_customer_name(self, text: str) -> str:
        """Extract customer name"""
        patterns = [
            r"customer[:\s]+([A-Za-z\s]+)",
            r"name[:\s]+([A-Za-z\s]+)",
            r"submitted by[:\s]+([A-Za-z\s]+)",
            r"from[:\s]+([A-Za-z\s]+)"
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                name = match.group(1).strip()
                if len(name) > 2 and len(name) < 100:
                    return name
        
        return "Not provided"
    
    def _extract_email(self, text: str) -> Optional[str]:
        """Extract email address"""
        pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
        match = re.search(pattern, text)
        return match.group(0) if match else None
    
    def _extract_phone(self, text: str) -> Optional[str]:
        """Extract phone number"""
        pattern = r"[\+]?[(]?[0-9]{3}[)\-]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}"
        match = re.search(pattern, text)
        return match.group(0) if match else None
    
    def _extract_location(self, text: str) -> str:
        """Extract customer location"""
        patterns = [
            r"location[:\s]+([A-Za-z\s,]+)",
            r"address[:\s]+([A-Za-z0-9\s,]+)",
            r"city[:\s]+([A-Za-z\s]+)"
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        
        return None
    
    def _extract_description(self, text: str) -> str:
        """Extract complaint description"""
        # Get first 2-3 sentences or first 200 characters of substantive content
        sentences = text.split('.')
        description = ""
        
        for sentence in sentences:
            if len(description) < 200 and len(sentence.strip()) > 20:
                description += sentence.strip() + ". "
        
        return description.strip() if description else "See detailed description"
    
    def _extract_detailed_description(self, text: str) -> str:
        """Extract detailed complaint description"""
        # Look for sections with detailed information
        patterns = [
            r"description[:\s]+(.+?)(?=\n[A-Z]|$)",
            r"details[:\s]+(.+?)(?=\n[A-Z]|$)",
            r"issue[:\s]+(.+?)(?=\n[A-Z]|$)",
            r"problem[:\s]+(.+?)(?=\n[A-Z]|$)"
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
            if match:
                content = match.group(1).strip()
                if len(content) > 50:
                    return content[:1000]
        
        # Return first 500 characters if no pattern matched
        return text[:500] if len(text) > 0 else "No detailed description available"
    
    def _extract_date(self, text: str) -> Optional[str]:
        """Extract date information"""
        # Look for common date patterns
        patterns = [
            r"date[:\s]+(\d{1,2}[-/]\d{1,2}[-/]\d{2,4})",
            r"(\d{1,2}[-/]\d{1,2}[-/]\d{2,4})",
            r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+\d{1,2},?\s+\d{4}"
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                try:
                    return match.group(1)
                except:
                    pass
        
        return None
    
    def _extract_issue_location(self, text: str) -> str:
        """Extract where the issue was found"""
        patterns = [
            r"location[:\s]+([A-Za-z\s,]+)",
            r"found[:\s]+([A-Za-z\s,]+)",
            r"warehouse[:\s]+([A-Za-z\s,0-9]+)",
            r"facility[:\s]+([A-Za-z\s,0-9]+)"
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        
        return None
    
    def _calculate_confidence(self, extracted_data: Dict[str, Any]) -> float:
        """Calculate confidence score for extraction"""
        total_fields = len(extracted_data)
        filled_fields = sum(1 for v in extracted_data.values() if v and v != "Not specified" and v != "Not provided")
        
        confidence = (filled_fields / total_fields) if total_fields > 0 else 0
        return round(confidence, 2)

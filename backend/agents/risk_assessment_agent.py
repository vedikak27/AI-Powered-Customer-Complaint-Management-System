"""
LangGraph-based AI agent for complaint risk assessment using Groq
"""
import json
import os
from typing import Any, Dict, List
from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

# Initialize Groq LLM
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY environment variable not set")

llm = ChatGroq(
    model="gemma2-9b-it",
    api_key=GROQ_API_KEY,
    temperature=0.7,
    max_tokens=1024
)

class RiskAssessmentOutput(BaseModel):
    """Risk assessment output structure"""
    risk_level: str = Field(description="Risk level: Critical, High, Medium, or Low")
    risk_score: float = Field(description="Risk score between 0 and 1")
    reasoning: str = Field(description="Detailed reasoning for the risk assessment")
    key_concerns: List[str] = Field(description="Key concerns identified")
    recommendations: List[str] = Field(description="Recommended actions")

@tool
def extract_complaint_severity_indicators(complaint_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Extract severity indicators from complaint data
    """
    indicators = {
        "mentions_safety": False,
        "mentions_patient_harm": False,
        "mentions_product_defect": False,
        "mentions_batch_issue": False,
        "complaint_type_severity": "low"
    }
    
    complaint_text = (complaint_data.get("description", "") + " " + 
                      complaint_data.get("detailed_description", "")).lower()
    
    # Check for safety-related keywords
    safety_keywords = ["safety", "injury", "harm", "death", "adverse", "side effect", 
                       "hospitali", "emergency", "poison", "toxic", "contamination"]
    if any(keyword in complaint_text for keyword in safety_keywords):
        indicators["mentions_safety"] = True
    
    # Check for patient harm
    harm_keywords = ["patient", "consumer", "harm", "injury", "death", "hospitali"]
    if any(keyword in complaint_text for keyword in harm_keywords):
        indicators["mentions_patient_harm"] = True
    
    # Check for product defect
    defect_keywords = ["defect", "damaged", "broken", "malfunction", "not working", "faulty"]
    if any(keyword in complaint_text for keyword in defect_keywords):
        indicators["mentions_product_defect"] = True
    
    # Check for batch/lot issues
    batch_keywords = ["batch", "lot", "multiple", "widespread", "recall", "all units"]
    if any(keyword in complaint_text for keyword in batch_keywords):
        indicators["mentions_batch_issue"] = True
    
    # Assess complaint type severity
    complaint_type = complaint_data.get("complaint_type", "").lower()
    if any(t in complaint_type for t in ["safety", "adverse", "injury", "death"]):
        indicators["complaint_type_severity"] = "high"
    elif any(t in complaint_type for t in ["quality", "efficacy", "documentation"]):
        indicators["complaint_type_severity"] = "medium"
    else:
        indicators["complaint_type_severity"] = "low"
    
    return indicators

@tool
def check_batch_scope(complaint_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Check if complaint affects single unit or multiple units/batches
    """
    batch_info = {
        "is_batch_related": False,
        "scope": "single_unit",
        "estimated_impact": "low"
    }
    
    description = (complaint_data.get("description", "") + " " + 
                   complaint_data.get("detailed_description", "")).lower()
    
    # Check for batch-related language
    batch_keywords = ["batch", "lot", "multiple", "all", "several", "many", "widespread"]
    if any(keyword in description for keyword in batch_keywords):
        batch_info["is_batch_related"] = True
        batch_info["scope"] = "multiple_units"
        batch_info["estimated_impact"] = "high"
    
    return batch_info

def create_risk_assessment_prompt(complaint_data: Dict[str, Any]) -> ChatPromptTemplate:
    """
    Create a prompt for risk assessment
    """
    template = """You are an expert pharmaceutical quality assurance analyst specializing in 
    customer complaint assessment and risk management. Analyze the following complaint and 
    provide a comprehensive risk assessment.
    
    COMPLAINT DETAILS:
    - Type: {complaint_type}
    - Product: {product_name}
    - Batch/Lot: {batch_lot_number}
    - Customer: {customer_name}
    - Location: {customer_location}
    
    COMPLAINT DESCRIPTION:
    {description}
    
    ADDITIONAL DETAILS:
    {detailed_description}
    
    SEVERITY INDICATORS DETECTED:
    - Safety Mentioned: {safety_flag}
    - Patient Harm Mentioned: {patient_harm_flag}
    - Product Defect: {defect_flag}
    - Batch Issue: {batch_flag}
    
    BATCH SCOPE ANALYSIS:
    - Is Batch Related: {is_batch_related}
    - Scope: {scope}
    
    Based on this information, please provide:
    1. A risk level assessment (Critical, High, Medium, or Low)
    2. A risk score from 0 to 1
    3. Detailed reasoning for your assessment
    4. Key concerns you've identified
    5. Recommended actions/next steps
    
    Format your response as JSON with these exact fields:
    {{
        "risk_level": "...",
        "risk_score": 0.0,
        "reasoning": "...",
        "key_concerns": ["...", "..."],
        "recommendations": ["...", "..."]
    }}
    """
    
    return ChatPromptTemplate.from_template(template)

async def assess_complaint_risk(complaint_data: Dict[str, Any]) -> RiskAssessmentOutput:
    """
    Main function to assess complaint risk using LangGraph workflow
    
    This function:
    1. Extracts severity indicators
    2. Checks batch scope
    3. Uses LLM to generate comprehensive risk assessment
    4. Returns structured risk assessment
    """
    
    # Extract severity indicators
    severity_indicators = extract_complaint_severity_indicators(complaint_data)
    
    # Check batch scope
    batch_analysis = check_batch_scope(complaint_data)
    
    # Create prompt
    prompt_template = create_risk_assessment_prompt(complaint_data)
    
    # Prepare prompt inputs
    prompt_input = {
        "complaint_type": complaint_data.get("complaint_type", "Unknown"),
        "product_name": complaint_data.get("product_name", "Unknown"),
        "batch_lot_number": complaint_data.get("batch_lot_number", "N/A"),
        "customer_name": complaint_data.get("customer_name", "Anonymous"),
        "customer_location": complaint_data.get("customer_location", "Unknown"),
        "description": complaint_data.get("description", ""),
        "detailed_description": complaint_data.get("detailed_description", ""),
        "safety_flag": severity_indicators["mentions_safety"],
        "patient_harm_flag": severity_indicators["mentions_patient_harm"],
        "defect_flag": severity_indicators["mentions_product_defect"],
        "batch_flag": severity_indicators["mentions_batch_issue"],
        "is_batch_related": batch_analysis["is_batch_related"],
        "scope": batch_analysis["scope"]
    }
    
    # Create chain and invoke
    chain = prompt_template | llm
    response = chain.invoke(prompt_input)
    
    # Parse response
    try:
        # Extract JSON from response
        response_text = response.content
        
        # Try to find JSON in the response
        import re
        json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
        if json_match:
            json_str = json_match.group(0)
            assessment_dict = json.loads(json_str)
        else:
            # If no JSON found, create a default assessment
            assessment_dict = {
                "risk_level": "Medium",
                "risk_score": 0.5,
                "reasoning": response_text,
                "key_concerns": ["Unable to parse structured response"],
                "recommendations": ["Manual review recommended"]
            }
        
        # Create output object
        output = RiskAssessmentOutput(
            risk_level=assessment_dict.get("risk_level", "Medium"),
            risk_score=float(assessment_dict.get("risk_score", 0.5)),
            reasoning=assessment_dict.get("reasoning", ""),
            key_concerns=assessment_dict.get("key_concerns", []),
            recommendations=assessment_dict.get("recommendations", [])
        )
        
        return output
        
    except json.JSONDecodeError as e:
        print(f"[v0] Error parsing JSON response: {e}")
        print(f"[v0] Raw response: {response.content}")
        # Return a default assessment on error
        return RiskAssessmentOutput(
            risk_level="Medium",
            risk_score=0.5,
            reasoning="Assessment could not be completed. Manual review recommended.",
            key_concerns=["Processing error"],
            recommendations=["Manual review required"]
        )

# Synchronous wrapper for FastAPI
def assess_complaint_risk_sync(complaint_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Synchronous wrapper for complaint risk assessment
    """
    import asyncio
    
    try:
        loop = asyncio.get_event_loop()
    except RuntimeError:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
    
    result = loop.run_until_complete(assess_complaint_risk(complaint_data))
    
    return {
        "risk_level": result.risk_level,
        "risk_score": result.risk_score,
        "reasoning": result.reasoning,
        "key_concerns": result.key_concerns,
        "recommendations": result.recommendations
    }

import logging
import re
from typing import Optional

import boto3
from botocore.exceptions import BotoCoreError, ClientError

from secretsmanager import get_bedrock_model_id, get_aws_region

logger = logging.getLogger(__name__)

# PII patterns to screen before sending to Bedrock
PII_PATTERNS = [
    # Email addresses
    re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'),
    # Phone numbers (various formats)
    re.compile(r'\b(?:\+?91[-.\s]?)?(?:\d{10}|\d{3}[-.\s]?\d{3}[-.\s]?\d{4})\b'),
    # Aadhaar numbers (12 digits)
    re.compile(r'\b\d{4}[-.\s]?\d{4}[-.\s]?\d{4}\b'),
    # PAN numbers (10 alphanumeric)
    re.compile(r'\b[A-Z]{5}\d{4}[A-Z]\b'),
    # Credit card numbers
    re.compile(r'\b(?:\d{4}[-.\s]?){3}\d{4}\b'),
    # Names with age/DOB context
    re.compile(r'\b(?:age|dob|date of birth|born)[:\s]+\d{1,2}[-/]\d{1,2}[-/]\d{2,4}\b', re.IGNORECASE),
    # Patient IDs or medical record numbers
    re.compile(r'\b(?:patient|mrn|medical record)[:\s]*[A-Z0-9-]+\b', re.IGNORECASE),
]

# Maximum query length to send to Bedrock
MAX_QUERY_LENGTH = 500


def screen_pii(text: str) -> str:
    """Screen and redact PII from text before sending to Bedrock.
    
    Args:
        text: The input text to screen.
        
    Returns:
        Text with PII redacted.
    """
    redacted = text
    for pattern in PII_PATTERNS:
        redacted = pattern.sub('[REDACTED]', redacted)
    return redacted


def semantic_search_assist(query: str) -> Optional[str]:
    """Use Bedrock to assist with semantic search understanding.
    
    This function sends ONLY the search query text to Bedrock for
    semantic understanding. No user profiles, clinical records,
    or transactions are ever sent.
    
    Args:
        query: The search query text (already screened for PII).
        
    Returns:
        Semantic interpretation or None if unavailable.
    """
    if not query or len(query.strip()) == 0:
        return None
    
    # Truncate to max length
    query = query[:MAX_QUERY_LENGTH].strip()
    
    # Screen for PII before sending
    screened_query = screen_pii(query)
    
    try:
        model_id = get_bedrock_model_id()
        region = get_aws_region()
        
        client = boto3.client(
            "bedrock-runtime",
            region_name=region,
        )
        
        # Use converse API for all Bedrock models
        prompt = f"""You are a healthcare search assistant. Given a search query, identify the most relevant medical specialty or department. Respond with ONLY the specialty name, nothing else.

Search query: {screened_query}

Relevant specialty:"""
        
        response = client.converse(
            modelId=model_id,
            messages=[
                {
                    "role": "user",
                    "content": [{"text": prompt}]
                }
            ],
            inferenceConfig={
                "maxTokens": 50,
                "temperature": 0.1,
                "topP": 0.9,
            }
        )
        
        # Extract text response
        content = response.get("output", {}).get("message", {}).get("content", [])
        if content and len(content) > 0:
            text = content[0].get("text", "").strip()
            if text:
                logger.info(f"Bedrock semantic assist for '{query}': '{text}'")
                return text
        
        return None
        
    except (BotoCoreError, ClientError) as e:
        logger.warning(f"Bedrock call failed: {e}")
        return None
    except Exception as e:
        logger.exception(f"Unexpected Bedrock error: {e}")
        return None


def get_semantic_associations(query: str) -> list[str]:
    """Get semantic associations for a search query.
    
    Returns a list of potentially relevant specialties/terms
    based on semantic understanding of the query.
    
    Args:
        query: The search query.
        
    Returns:
        List of associated terms/specialties.
    """
    result = semantic_search_assist(query)
    if result:
        # Clean and return as list
        associations = [term.strip() for term in result.split(',') if term.strip()]
        return associations[:5]  # Limit to top 5
    return []

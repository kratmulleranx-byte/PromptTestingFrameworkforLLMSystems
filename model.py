# model.py
"""
Lightweight LLM wrapper for prompt testing demo.
Simulates an LLM-based classification system.
"""

import re
import json


def classify_with_prompt(prompt_template, text, temperature=0.0):
    """
    Simulates LLM classification using a prompt template.
    
    Args:
        prompt_template: String with {text} placeholder
        text: Input text to classify
        temperature: Sampling temperature (0.0 = deterministic)
    
    Returns:
        dict: {"category": str, "confidence": float}
    """
    
    # Format prompt
    prompt = prompt_template.format(text=text)
    
    # Simulate LLM response based on keywords
    # (In production, this would be actual LLM API call)
    response = _simulate_llm_response(text, prompt)
    
    # Parse response
    result = _parse_response(response)
    
    return result


def _simulate_llm_response(text, prompt):
    """
    Simulates LLM output based on keywords in text.
    Different prompt formats may affect reliability.
    """
    text_lower = text.lower()
    
    # Keyword-based classification (simulating LLM reasoning)
    if any(word in text_lower for word in ["bill", "charge", "payment", "invoice", "refund"]):
        category = "billing"
        confidence = 0.85
    elif any(word in text_lower for word in ["crash", "error", "bug", "broken", "not working"]):
        category = "technical"
        confidence = 0.90
    elif any(word in text_lower for word in ["cancel", "unsubscribe", "terminate", "close account"]):
        category = "cancellation"
        confidence = 0.88
    else:
        category = "general"
        confidence = 0.60
    
    # Check if prompt requests JSON format
    if "JSON" in prompt or "json" in prompt:
        return f'{{"category": "{category}", "confidence": {confidence}}}'
    else:
        return category


def _parse_response(response):
    """
    Parses LLM response into structured format.
    Handles both plain text and JSON responses.
    """
    # Try JSON parsing first
    try:
        # Extract JSON from response
        json_match = re.search(r'\{.*\}', response, re.DOTALL)
        if json_match:
            data = json.loads(json_match.group())
            return {
                "category": data.get("category", "general"),
                "confidence": float(data.get("confidence", 0.5))
            }
    except (json.JSONDecodeError, ValueError):
        pass
    
    # Fallback: plain text parsing
    response_lower = response.strip().lower()
    
    valid_categories = ["billing", "technical", "cancellation", "general"]
    for category in valid_categories:
        if category in response_lower:
            return {"category": category, "confidence": 0.75}
    
    # Last resort fallback
    return {"category": "general", "confidence": 0.5}
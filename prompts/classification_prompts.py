# prompts/classification_prompts.py
"""
Prompt templates for support ticket classification.
Testing different prompt variations to find most reliable format.
"""

# Version 1: Direct instruction
PROMPT_V1 = """Classify this support ticket into one category: billing, technical, cancellation, or general.

Ticket: {text}

Category:"""

# Version 2: JSON output format
PROMPT_V2 = """Classify this support ticket.

Categories: billing, technical, cancellation, general

Ticket: {text}

Return JSON: {{"category": "...", "confidence": 0.0-1.0}}"""

# Version 3: Few-shot examples
PROMPT_V3 = """Classify support tickets into categories.

Examples:
- "I was charged twice" → billing
- "App crashes on startup" → technical
- "Cancel my subscription" → cancellation

Ticket: {text}

Category:"""

# Version 4: Step-by-step reasoning
PROMPT_V4 = """Analyze this support ticket step by step:

1. Identify key words
2. Determine intent
3. Choose category: billing, technical, cancellation, or general

Ticket: {text}

Category:"""

# Version 5: Role-based prompt
PROMPT_V5 = """You are a customer support AI that categorizes tickets.

Categories: billing, technical, cancellation, general

Ticket: {text}

Category:"""
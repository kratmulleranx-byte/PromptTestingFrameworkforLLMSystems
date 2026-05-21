# Prompt Testing Framework for LLM Systems

Systematic testing for LLM-based systems where outputs are generated text.

This is my lab project for exploring prompt testing — how to validate that different prompt variations produce consistent, reliable results.

## The Problem

LLM-based systems are different from traditional ML:
- Outputs are generated text, not fixed predictions
- Small prompt changes can drastically affect results
- Same prompt with different temperatures produces different outputs
- No "correct answer" to assert against

**Testing challenges:**
- How do you know if a prompt is reliable?
- Which prompt format works best?
- Do all your prompts agree on the same input?
- Are prompts vulnerable to injection attacks?

## The Approach

Prompt testing validates **consistency and reliability** across prompt variations:

✅ **Variation testing** — Different prompt formats should produce same category  
✅ **Cross-prompt consistency** — All prompts should agree on clear cases  
✅ **Output format validation** — Responses always return valid schema  
✅ **Edge case handling** — Empty, ambiguous, very long inputs  
✅ **Temperature stability** — Deterministic at temp=0  
✅ **Prompt injection safety** — Resists instruction override attempts  

## What This Tests

**5 Prompt Variations:**
1. Direct instruction (`"Classify this ticket..."`)
2. JSON output format (`"Return JSON: {...}"`)
3. Few-shot examples (`"Examples: ... → category"`)
4. Step-by-step reasoning (`"Analyze step by step..."`)
5. Role-based prompt (`"You are a customer support AI..."`)

**Test Coverage:**
- Each variation handles test cases correctly
- All variations agree on same input
- Output schema is always valid
- Edge cases (empty, ambiguous, long) handled gracefully
- Deterministic at temperature=0
- Resistant to prompt injection

## Running It
```bash
pip install -r requirements.txt
python -m pytest tests/test_prompt_variations.py -v
```

**Expected output:**
```
collected 31 items

tests/test_prompt_variations.py::test_prompt_v1_produces_correct_category[...] PASSED
tests/test_prompt_variations.py::test_all_prompts_agree_on_billing_case PASSED
tests/test_prompt_variations.py::test_response_has_required_fields PASSED
...
==================== 31 passed in 0.25s ====================
```

## Project Structure
```
prompt-testing-demo/
├── model.py                      # LLM wrapper (mock for demo)
├── prompts/
│   └── classification_prompts.py # 5 prompt variations
├── tests/
│   └── test_prompt_variations.py # Prompt testing suite
└── requirements.txt
```

## Key Insight

**In LLM systems, the prompt IS the code.**

Traditional software: change code → test behavior  
LLM systems: change prompt → test behavior

Prompt testing ensures:
- Your prompts are reliable
- Changes don't break consistency
- Edge cases are handled
- System behaves predictably

## What I Learned

**Small prompt changes have big effects.** Adding "step by step" or few-shot examples can drastically change output quality.

**Cross-prompt agreement is a good signal.** If 5 different prompts agree on a classification, it's probably correct.

**JSON format prompts are more reliable.** Structured output requests reduce parsing errors.

**Temperature=0 doesn't mean deterministic.** Different prompt phrasings at temp=0 can still produce different results.

**Prompt injection is real.** Need to test that malicious inputs don't override system instructions.

## Real-World Usage

This pattern works for:

✅ **Classification systems** (support tickets, sentiment analysis)  
✅ **Extraction tasks** (named entity recognition, data extraction)  
✅ **Generation systems** (content creation, summarization)  
✅ **Conversational AI** (chatbots, virtual assistants)  

Run these tests:
- Before deploying new prompts
- In CI/CD (automated prompt validation)
- When comparing prompt variations
- After LLM model updates

## What's Next

Planning to add:
- [ ] A/B testing framework for prompt comparison
- [ ] Confidence calibration tests
- [ ] Multi-turn conversation testing
- [ ] Integration with actual LLM APIs (OpenAI, Anthropic)

## Why This Exists

I'm learning AI QA and wanted hands-on experience with prompt engineering testing patterns.

This is a lab project — not production code, but hopefully useful for others exploring LLM testing.

Feedback welcome if you've dealt with prompt testing in real systems.
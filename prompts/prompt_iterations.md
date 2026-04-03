# Prompt Engineering Iterations

This document logs the attempts to achieve structured JSON extraction using the base Llama 3.2 3B model via prompt engineering.

## Prompt Version 1: Direct Instruction
> Extract all invoice fields: vendor, invoice_number, date, due_date, currency, subtotal, tax, total, line_items. Return JSON.

**Result**: 
- Wrapped in markdown code fences.
- Included conversational filler: "Sure, here is the JSON..."
- Variable key names (e.g., `invoiceNo` instead of `invoice_number`).

## Prompt Version 2: Multi-Constraint Prompt
> You are a JSON extraction agent. Extract the following fields from the document text. You must return ONLY a raw JSON object. NO markdown, NO code fences, NO explanation.
> Fields: vendor, invoice_number, date (YYYY-MM-DD), due_date (YYYY-MM-DD), currency (ISO), subtotal, tax, total, line_items (array).

**Result**:
- Still frequently included code fences (```json).
- Improved key consistency but still hallucinated empty strings for missing values instead of `null`.

## Prompt Version 3: Few-Shot Prompting
> Extract document fields as JSON. 
> Example Input: Invoice #123 FROM: Tech...
> Example Output: {"vendor": "Tech", ...}
> 
> Input: <Actual Document Text>
> Output:

**Result**:
- Best performance among prompts.
- PSR increased to ~30% on simple documents, but still failed on multi-page or complex layouts where it would revert to explanatory text.

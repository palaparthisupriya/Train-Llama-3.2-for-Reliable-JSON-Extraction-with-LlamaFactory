# Failure Analysis 01: Omitted Optional Field

## Raw Document Text
```
Invoice ID: INV-9988
Date: 2024-11-12
Vendor: Office Depot
Items:
- Paper: 10 x 5.0
Total: 50.0 USD
```

## Expected JSON Output
```json
{
  "vendor": "Office Depot",
  "invoice_number": "INV-9988",
  "date": "2024-11-12",
  "due_date": null,
  "currency": "USD",
  "subtotal": 50.0,
  "tax": null,
  "total": 50.0,
  "line_items": [{"description": "Paper", "quantity": 10, "unit_price": 5.0}]
}
```

## Model's Actual Output
```json
{
  "vendor": "Office Depot",
  "invoice_number": "INV-9988",
  "date": "2024-11-12",
  "currency": "USD",
  "subtotal": 50.0,
  "total": 50.0,
  "line_items": [{"description": "Paper", "quantity": 10, "unit_price": 5.0}]
}
```

## Structured Analysis
- **What went wrong**: The model omitted the `due_date` and `tax` keys instead of setting them to `null`.
- **Why it likely failed**: The training data might have had examples where `null` was the majority case, but the model occasionally reverts to "compression" by omitting missing keys entirely to save tokens, failing the schema requirement for presence of all keys.
- **Proposed Training Data Change**: Add 10-15 more examples specifically where optional fields are clearly labeled as "N/A" or "None" in the text, ensuring the output explicitly contains `"key": null`.

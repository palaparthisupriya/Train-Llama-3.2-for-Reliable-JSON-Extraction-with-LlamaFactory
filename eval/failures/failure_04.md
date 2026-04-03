# Failure Analysis 04: Arithmetic Hallucination

## Raw Document Text
```
Invoice: INV-1111
Item A: 2 x 150.0 = 300.0
Item B: 1 x 50.0 = 50.0
Total: 350.0 USD
```

## Expected JSON Output
```json
{
  "vendor": "Unknown",
  "invoice_number": "INV-1111",
  "date": null,
  "due_date": null,
  "currency": "USD",
  "subtotal": 350.0,
  "tax": null,
  "total": 350.0,
  "line_items": [
    {"description": "Item A", "quantity": 2, "unit_price": 150.0},
    {"description": "Item B", "quantity": 1, "unit_price": 50.0}
  ]
}
```

## Model's Actual Output
```json
{
  "vendor": "Unknown",
  "invoice_number": "INV-1111",
  "date": null,
  "due_date": null,
  "currency": "USD",
  "subtotal": 350.0,
  "tax": 35.0,
  "total": 385.0,
  "line_items": [
    {"description": "Item A", "quantity": 2, "unit_price": 150.0},
    {"description": "Item B", "quantity": 1, "unit_price": 50.0}
  ]
}
```

## Structured Analysis
- **What went wrong**: The model hallucinated a `tax` of 35.0 and updated the `total` to 385.0, even though the source text explicitly stated a total of 350.0 and mentioned no tax.
- **Why it likely failed**: The model might have been over-exposed to "10% tax" examples in training and applied it as a default logic when the extraction task felt "too simple".
- **Proposed Training Data Change**: Add 20 examples of "Flat Fee" invoices where tax is explicitly 0 or absent, reinforcing the "extraction-only" behavior over "calculation" behavior.

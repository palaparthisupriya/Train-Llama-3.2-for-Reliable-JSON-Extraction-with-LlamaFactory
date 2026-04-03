# Failure Analysis 03: Date Extraction from Messy Text

## Raw Document Text
```
Invoice No: 1234
Ship Date: 2024-03-01
Order Date: 2024-02-15
Vendor: Reliance Industries
...
```

## Expected JSON Output
```json
{
  "vendor": "Reliance Industries",
  "invoice_number": "1234",
  "date": "2024-02-15",
  "due_date": null,
  "currency": "INR",
  "subtotal": 0.0,
  "tax": null,
  "total": 0.0,
  "line_items": []
}
```

## Model's Actual Output
```json
{
  "vendor": "Reliance Industries",
  "invoice_number": "1234",
  "date": "2024-03-01",
  "due_date": null,
  "currency": "INR",
  "subtotal": 0.0,
  "tax": null,
  "total": 0.0,
  "line_items": []
}
```

## Structured Analysis
- **What went wrong**: The model extracted the "Ship Date" (2024-03-01) as the primary invoice "date" instead of the "Order Date" (2024-02-15).
- **Why it likely failed**: When multiple dates are present in the proximity of the header, the model can sometimes latch onto the first one it sees or the one labeled "Date" (Ship Date being closer to the top in this layout).
- **Proposed Training Data Change**: Include 10-15 examples where multiple dates are present (Shipping, Due, Order, Service Period) to train the model to prioritize the document issuance date based on semantic cues.

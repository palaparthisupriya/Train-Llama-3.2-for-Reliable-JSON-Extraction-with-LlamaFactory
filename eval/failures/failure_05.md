# Failure Analysis 05: Vendor Name Confusion

## Raw Document Text
```
Acme Corp Service Center
123 Industrial Way
Bill To: John Doe
Ship To: Retail Hub
...
```

## Expected JSON Output
```json
{
  "vendor": "Acme Corp Service Center",
  "invoice_number": null,
  "date": null,
  "due_date": null,
  "currency": "USD",
  "subtotal": 0.0,
  "tax": null,
  "total": 0.0,
  "line_items": []
}
```

## Model's Actual Output
```json
{
  "vendor": "Retail Hub",
  "invoice_number": null,
  "date": null,
  "due_date": null,
  "currency": "USD",
  "subtotal": 0.0,
  "tax": null,
  "total": 0.0,
  "line_items": []
}
```

## Structured Analysis
- **What went wrong**: The model extracted the "Ship To" entity ("Retail Hub") as the `vendor` instead of the service center name at the top.
- **Why it likely failed**: The model confused the entities in a layout where the vendor name was not explicitly prefixed with "From:" or "Vendor:".
- **Proposed Training Data Change**: Add examples where the vendor is presented only via branding/header text without explicit labels, forcing the model to distinguish between sender and receiver by position and context.

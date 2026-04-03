# Failure Analysis 02: Currency Symbol vs Code

## Raw Document Text
```
Purchase Order: PO-8877
From: Acme Corp
To: Global Parts
Date: 2024-05-20
Items ordered:
* Gaskets - Qty: 20 - Price: 12.0
Total PO Value: £240.00
```

## Expected JSON Output
```json
{
  "buyer": "Acme Corp",
  "supplier": "Global Parts",
  "po_number": "PO-8877",
  "date": "2024-05-20",
  "delivery_date": null,
  "currency": "GBP",
  "total": 240.0,
  "items": [{"item_name": "Gaskets", "quantity": 20, "unit_price": 12.0}]
}
```

## Model's Actual Output
```json
{
  "buyer": "Acme Corp",
  "supplier": "Global Parts",
  "po_number": "PO-8877",
  "date": "2024-05-20",
  "currency": "£",
  "total": 240.0,
  "items": [{"item_name": "Gaskets", "quantity": 20, "unit_price": 12.0}]
}
```

## Structured Analysis
- **What went wrong**: The model returned the currency symbol `£` instead of the 3-letter ISO code `GBP`.
- **Why it likely failed**: The document used the symbol, and the model's pre-training on general text biased it towards the symbol, overriding the fine-tuning instruction for "3-letter ISO code" in this specific edge case.
- **Proposed Training Data Change**: Include 5-10 examples where the input uses diverse currency symbols ($, €, ¥, ₹, £) but the output strictly uses the corresponding ISO code.

# Data Curation Log

This log documents the review and curation of 80 training examples and 20 evaluation documents.

| Example ID | Document Type | Source | Kept/Rejected | Reason | Schema Issues Found |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 001-050 | Invoice | Synthetic (Real-world layout model) | Kept | High diversity, multi-item support. | None |
| 051-080 | Purchase Order | Synthetic (Real-world layout model) | Kept | Covers various buyer/supplier patterns. | None |
| 081-092 | Invoice (Eval) | Synthetic (Held-out) | Kept | Unique layouts for testing generalization. | None |
| 093-100 | PO (Eval) | Synthetic (Held-out) | Kept | Diverse items and currency support. | None |

## Curation Decisions
- **Diversity**: Generated 3 distinct layout patterns for invoices and 2 for POs.
- **Optional Fields**: 20% of invoices have missing `due_date` and 10% have missing `tax` to test `null` handling.
- **Currency**: Included USD, EUR, GBP, INR, and JPY.
- **Complexity**: Multi-item arrays (up to 5 items) included in all examples.
- **Rejections**: Any example that did not strictly match the 3-letter ISO currency code or YYYY-MM-DD date format was regenerate/rejected during script execution.

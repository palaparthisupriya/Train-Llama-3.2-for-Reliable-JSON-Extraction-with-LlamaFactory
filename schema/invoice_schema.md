# Invoice Schema

This schema defines the structured output for invoice extraction. Every training and evaluation example must strictly follow this structure.

## Fields

| Key | Type | Description | Format | Absent/Missing Value |
| :--- | :--- | :--- | :--- | :--- |
| `vendor` | string | Name of the company issuing the invoice. | Text | `null` |
| `invoice_number` | string | Unique identifier for the invoice. | Alphanumeric | `null` |
| `date` | string | Date the invoice was issued. | `YYYY-MM-DD` | `null` |
| `due_date` | string | Date by which payment is expected. | `YYYY-MM-DD` | `null` |
| `currency` | string | ISO 4217 currency code. | 3-letter uppercase (e.g., USD, EUR) | `null` |
| `subtotal` | float | Total amount before taxes. | Decimal | `0.0` |
| `tax` | float | Total tax amount. | Decimal | `null` |
| `total` | float | Total amount due including taxes. | Decimal | `0.0` |
| `line_items` | array | List of individual items or services. | Array of objects | `[]` |

### `line_items` Object

| Key | Type | Description | Format |
| :--- | :--- | :--- | :--- |
| `description` | string | Brief description of the item or service. | Text |
| `quantity` | integer | Number of units purchased. | Integer |
| `unit_price` | float | Price per single unit. | Decimal |

## Consistency Rules
- Dates must always be in `YYYY-MM-DD` format.
- Currency must always be a 3-letter ISO code.
- Fields that are absent in the source document should be set to `null` (for optional fields) or `0.0`/`[]` as specified.
- No markdown formatting or explanation should wrap the JSON.

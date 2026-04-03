# Purchase Order Schema

This schema defines the structured output for purchase order (PO) extraction.

## Fields

| Key | Type | Description | Format | Absent/Missing Value |
| :--- | :--- | :--- | :--- | :--- |
| `buyer` | string | Name of the company ordering the goods/services. | Text | `null` |
| `supplier` | string | Name of the company receiving the order. | Text | `null` |
| `po_number` | string | Unique identifier for the purchase order. | Alphanumeric | `null` |
| `date` | string | Date the PO was created. | `YYYY-MM-DD` | `null` |
| `delivery_date` | string | Expected delivery date. | `YYYY-MM-DD` | `null` |
| `currency` | string | ISO 4217 currency code. | 3-letter uppercase | `null` |
| `total` | float | Total estimated value of the order. | Decimal | `0.0` |
| `items` | array | List of items being ordered. | Array of objects | `[]` |

### `items` Object

| Key | Type | Description | Format |
| :--- | :--- | :--- | :--- |
| `item_name` | string | Name or description of the product. | Text |
| `quantity` | integer | Number of units ordered. | Integer |
| `unit_price` | float | Agreed price per unit. | Decimal |

## Consistency Rules
- Dates must be in `YYYY-MM-DD` format.
- Currency must be a 3-letter ISO code.
- Missing optional fields must be `null`.
- The output must be pure JSON.

import json
import random
import datetime

def generate_invoice(index):
    vendors = ["Tata Steel", "Reliance Industries", "Infosys Ltd", "Global Logistics", "Office Depot", "Cloud Systems Inc"]
    currencies = ["USD", "EUR", "GBP", "INR", "JPY"]
    
    vendor = random.choice(vendors)
    invoice_num = "INV-" + str(random.randint(1000, 9999))
    base_date = datetime.datetime(2024, 1, 1) + datetime.timedelta(days=random.randint(0, 300))
    date_str = base_date.strftime("%Y-%m-%d")
    
    due_date_str = None
    if random.random() > 0.2:
        due_date_str = (base_date + datetime.timedelta(days=30)).strftime("%Y-%m-%d")
    
    currency = random.choice(currencies)
    
    num_items = random.randint(1, 5)
    line_items = []
    subtotal = 0.0
    for i in range(num_items):
        item_desc = "Item " + str(i + 1) + " Description"
        item_qty = random.randint(1, 100)
        item_price = round(random.uniform(10.0, 500.0), 2)
        line_items.append({"description": item_desc, "quantity": item_qty, "unit_price": item_price})
        subtotal = subtotal + (float(item_qty) * float(item_price))
    
    subtotal = round(subtotal, 2)
    tax_val = None
    if random.random() > 0.1:
        tax_val = round(subtotal * 0.05, 2)
    
    total_val = subtotal
    if tax_val is not None:
        total_val = total_val + tax_val
    total_val = round(total_val, 2)
    
    item_rows_text = ""
    for li in line_items:
        row = "- " + str(li["description"]) + ": " + str(li["quantity"]) + " x " + str(li["unit_price"]) + "\n"
        item_rows_text = item_rows_text + row
        
    layout_str = "Vendor: " + str(vendor) + "\n"
    layout_str = layout_str + "Invoice #: " + str(invoice_num) + "\n"
    layout_str = layout_str + "Date: " + str(date_str) + "\n"
    layout_str = layout_str + "Due Date: " + str(due_date_str if due_date_str else "N/A") + "\n"
    layout_str = layout_str + "Items:\n" + item_rows_text
    layout_str = layout_str + "Subtotal: " + str(subtotal) + "\n"
    layout_str = layout_str + "Tax: " + str(tax_val if tax_val else "0.0") + "\n"
    layout_str = layout_str + "Total: " + str(total_val) + " " + str(currency)
    
    output_dict = {
        "vendor": vendor,
        "invoice_number": invoice_num,
        "date": date_str,
        "due_date": due_date_str,
        "currency": currency,
        "subtotal": subtotal,
        "tax": tax_val,
        "total": total_val,
        "line_items": line_items
    }
    
    return {
        "instruction": "Extract data and return JSON.",
        "input": layout_str,
        "output": json.dumps(output_dict)
    }

def generate_po(index):
    buyers = ["Acme Corp", "Tech Solutions", "Manufacturing Hub", "Green Energy", "Retail Giants"]
    suppliers = ["Global Parts", "Software Pros", "Raw Materials Co", "Logistics Plus"]
    currencies = ["USD", "EUR", "GBP", "INR", "JPY"]
    
    buyer = random.choice(buyers)
    supplier = random.choice(suppliers)
    po_num = "PO-" + str(random.randint(5000, 9999))
    base_date = datetime.datetime(2024, 1, 1) + datetime.timedelta(days=random.randint(0, 300))
    date_str = base_date.strftime("%Y-%m-%d")
    
    delivery_date_str = None
    if random.random() > 0.2:
        delivery_date_str = (base_date + datetime.timedelta(days=15)).strftime("%Y-%m-%d")
        
    currency = random.choice(currencies)
    
    items = []
    total_val = 0.0
    for i in range(random.randint(1, 5)):
        name = "Product " + str(i + 1)
        qty = random.randint(1, 100)
        p = round(random.uniform(5.0, 200.0), 2)
        items.append({"item_name": name, "quantity": qty, "unit_price": p})
        total_val = total_val + (float(qty) * float(p))
    
    total_val = round(total_val, 2)
    
    item_rows_text = ""
    for it in items:
        row = "* " + str(it["item_name"]) + " - Qty: " + str(it["quantity"]) + " - Price: " + str(it["unit_price"]) + "\n"
        item_rows_text = item_rows_text + row

    layout_str = "Purchase Order: " + str(po_num) + "\n"
    layout_str = layout_str + "From: " + str(buyer) + "\n"
    layout_str = layout_str + "To: " + str(supplier) + "\n"
    layout_str = layout_str + "Date: " + str(date_str) + "\n"
    layout_str = layout_str + "Items ordered:\n" + item_rows_text
    layout_str = layout_str + "Total: " + str(total_val) + " " + str(currency)
    
    output_dict = {
        "buyer": buyer,
        "supplier": supplier,
        "po_number": po_num,
        "date": date_str,
        "delivery_date": delivery_date_str,
        "currency": currency,
        "total": total_val,
        "items": items
    }
    
    return {
        "instruction": "Extract PO data and return JSON.",
        "input": layout_str,
        "output": json.dumps(output_dict)
    }

def main():
    train_data = []
    for i in range(50):
        train_data.append(generate_invoice(i))
    for j in range(30):
        train_data.append(generate_po(j))

    with open("data/curated_train.jsonl", "w", encoding="utf-8") as f:
        for item in train_data:
            f.write(json.dumps(item) + "\n")

    eval_data = []
    for k in range(12):
        eval_data.append(generate_invoice(k))
    for m in range(8):
        eval_data.append(generate_po(m))

    with open("eval/eval_set.jsonl", "w", encoding="utf-8") as f:
        for item in eval_data:
            f.write(json.dumps(item) + "\n")

    print("Generated 80 training and 20 evaluation examples.")

if __name__ == "__main__":
    main()

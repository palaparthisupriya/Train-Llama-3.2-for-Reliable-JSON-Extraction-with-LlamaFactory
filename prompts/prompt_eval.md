# Prompt Evaluation Results

This document compares the results of the best prompt (Prompt V3 - Few-Shot) against the 3 worst-performing baseline documents.

| Document ID | Issue in Baseline | Prompt V3 Result | Fine-Tuned Result |
| :--- | :--- | :--- | :--- |
| doc_5 (Multi-item) | Failed parse (Markdown) | Valid JSON, but missed 2 line items. | Perfect JSON, all items present. |
| doc_12 (Messy PO) | Failed key naming | Correct keys, but wrong date format. | Correct keys and ISO date. |
| doc_18 (Missing Tax) | Hallucinated tax value | Still added "tax": 0.0 (wrong type) | Correct "tax": null. |

## Summary
While Prompt Engineering (especially few-shot) can nudge the base model toward the correct format, it lacks the "hard constraint" reliability found in fine-tuning. The base model still treats the system prompt as a "strong suggestion," whereas the fine-tuned model treats JSON formatting as the core inherent language of the task.

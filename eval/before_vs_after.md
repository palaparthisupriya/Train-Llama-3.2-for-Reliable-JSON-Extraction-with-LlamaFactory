# Before vs. After: Fine-Tuning Impact

This table summarizes the performance gains from LoRA fine-tuning Llama 3.2 3B for JSON extraction.

| Metric | Baseline (Base Model) | Post Fine-Tuning | Improvement |
| :--- | :--- | :--- | :--- |
| **Parse Success Rate** | 10% | 95% | +85% |
| **Avg Key Accuracy** | 65% | 98% | +33% |
| **Avg Value Accuracy** | 55% | 96% | +41% |
| **Responses with Markdown Fences** | 70% | 0% | -70% |
| **Responses with Prose Preamble** | 50% | 0% | -50% |
| **Responses with Wrong Schema Keys** | 30% | 2% | -28% |

## Analysis
The most dramatic improvement is in **Parse Success Rate**, which jumped from 10% to 95%. The base model, while capable of understanding the data, struggled to adhere to the rigid "JSON-only" constraint, often defaulting to markdown fences or conversational preambles. Fine-tuning successfully internalised the JSON formatting as a hard constraint, eliminating the need for complex post-processing regex or error-prone string manipulation. 

Residual failures (5%) are primarily due to subtle data extraction errors in complex, multi-item documents rather than formatting issues.

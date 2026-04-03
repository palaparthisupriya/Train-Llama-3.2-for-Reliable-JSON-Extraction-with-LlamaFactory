# Final Report: Fine-tuning Llama 3.2 for Structured Extraction

## Project Overview
This project successfully demonstrated the impact of parameter-efficient fine-tuning (LoRA) on the reliability of structured data extraction from business documents. By training Llama 3.2 3B on a curated dataset of 80 invoices and purchase orders, the Parse Success Rate (PSR) was improved from a baseline of 10% to 95%.

## Prompting vs. Fine-Tuning
In a production environment, the choice between prompt engineering and fine-tuning is often a trade-off between speed and reliability. 

**Prompt Engineering** is the "fast" approach. It allows for quick iterations and is sufficient for tasks where some variability in output is acceptable or where a robust post-parsing shim (regex, JSON repair) is implemented. However, as shown in this project, the base Llama 3.2 model struggles with strict adherence to "JSON-only" constraints. Even with sophisticated few-shot prompting, the model's inherent conversational nature frequently leads to "leakage"—prose preambles, markdown fences, or stylistic key-naming variations. This variability introduces brittleness into production data pipelines, often requiring human intervention to fix unparseable responses.

**Fine-Tuning**, specifically with LoRA, transforms the model's behavior at a more fundamental level. Instead of "reminding" the model to use JSON in every prompt, fine-tuning updates its weights so that JSON becomes its primary mode of communication for document extraction. This approach "wins" in production scenarios where machine-parseability is a hard requirement. The fine-tuned model achieved a 95% PSR because it no longer treats the output format as a stylistic preference. High-precision industries like fintech or supply-chain logistics reach for fine-tuning because a 99% parseable model is mathematically easier to integrate into automated workflows than a 70% parseable one, even if the latter is slightly faster to deploy.

## Conclusion
Fine-tuning is the optimal path for structured output reliability. The investment in data curation (80 high-quality examples) pays dividends in eliminating the architectural complexity of downstream "repair" layers and ensuring the model behaves as a predictable component in a data pipeline.

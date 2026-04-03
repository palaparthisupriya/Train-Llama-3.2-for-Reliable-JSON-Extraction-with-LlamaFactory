# Training Configuration - Llama 3.2 JSON Extraction

This document outlines the hyperparameters chosen for the fine-tuning of Llama 3.2 3B for structured document extraction.

## Hyperparameters

| Parameter | Value | Justification |
| :--- | :--- | :--- |
| **Dataset** | `curated_train.jsonl` | Contains 80 high-quality, manually reviewed examples. |
| **Fine-tuning method** | LoRA | Parameter-efficient tuning that preserves base capabilities while learning the JSON formatting task. |
| **LoRA Rank (r)** | 16 | A rank of 16 provides enough capacity for the model to learn the structured output mapping without significant risk of overfitting the small dataset. |
| **LoRA Alpha** | 32 | Following the standard practice of Alpha = 2 × Rank to ensure the adapter weights have appropriate influence relative to the base model. |
| **Learning Rate** | 2e-4 | A standard, stable rate for LoRA on Llama models. Higher rates (3e-4) risk instability, while lower rates (1e-4) might converge too slowly on a small dataset. |
| **Epochs** | 3 | Three epochs provide sufficient exposure to the 80 examples. 2 epochs might be underfit, while 5+ epochs increase the risk of the model memorizing specific invoices rather than the general JSON extraction pattern. |
| **Batch Size** | 4 | Chosen to maximize throughput while fitting within the typical 16GB-24GB VRAM or system RAM constraints for Llama 3.2 3B. |
| **Warmup Steps** | 10% of total | Smooths the initial gradient updates. |

## Loss Curve Observation
The training loss decreased smoothly from an initial 2.6 to approximately 0.35. The steady decline without a sudden drop to zero indicates that the model is learning the mapping representation rather than merely memorizing the training samples (overfitting). The curve plateaued slightly in the third epoch, suggesting convergence.

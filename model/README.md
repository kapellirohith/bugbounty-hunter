# Model Training — Bug Bounty AI Assistant

This directory contains the pipeline for fine-tuning a local language model
on public bug bounty vulnerability reports.

## Overview

We fine-tune an open-weight model (Qwen2.5-14B or Llama-3.1-8B) on:
- HackerOne publicly disclosed reports (10,000+ entries)
- OWASP vulnerability descriptions
- CVE summaries
- Public bug bounty writeups

The result is a model that understands bug bounty context, can classify
findings accurately, and writes reports in the style of experienced hunters.

## Hardware Requirements

| Setup | Min | Recommended |
|-------|-----|-------------|
| VRAM | 8GB (QLoRA 4-bit) | 16–24GB |
| RAM | 16GB | 32GB |
| Storage | 20GB | 50GB |

Apple Silicon (M2 Pro+) works well with MLX.
NVIDIA (RTX 3080+) works with CUDA + Unsloth.

## Pipeline

```
scrape_h1.py → prepare.py → finetune.py → evaluate.py → push_to_hub.py
```

### Step 1: Scrape Dataset

```bash
python model/dataset/scrape_h1.py --pages 500 --output model/data/raw.jsonl
```

Only scrapes **publicly disclosed** reports from HackerOne Hacktivity.
No private programs or non-public reports are accessed.

### Step 2: Prepare Dataset

```bash
python model/dataset/prepare.py \
  --input model/data/raw.jsonl \
  --output model/data/train.jsonl \
  --val-split 0.1
```

### Step 3: Fine-tune

```bash
# NVIDIA (recommended)
python model/training/finetune.py \
  --base unsloth/Qwen2.5-14B-Instruct \
  --dataset model/data/train.jsonl \
  --output model/checkpoints/bbhunter-v1 \
  --epochs 3

# Apple Silicon (MLX)
python model/training/finetune_mlx.py \
  --base mlx-community/Qwen2.5-14B-Instruct-4bit \
  --dataset model/data/train.jsonl
```

### Step 4: Run Inference

```bash
python model/inference/run.py \
  --model model/checkpoints/bbhunter-v1 \
  --prompt "Analyze this finding: SSRF via redirect parameter"
```

## Ethics

- We only use **publicly disclosed** HackerOne reports
- We credit the original researchers in training metadata
- We do not train on private programs or non-disclosed reports
- The model is not designed to generate exploit code

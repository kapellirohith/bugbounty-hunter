#!/usr/bin/env python3
"""
finetune.py — Fine-tune a base model on bug bounty data.
Uses Unsloth for 2x faster training on NVIDIA GPUs.

Requirements:
  pip install unsloth transformers datasets trl

Usage:
  python model/training/finetune.py \
    --base unsloth/Qwen2.5-14B-Instruct \
    --dataset model/data/train.jsonl \
    --output model/checkpoints/bbhunter-v1
"""
import argparse, json
from pathlib import Path

def load_dataset_from_jsonl(path: str) -> list[dict]:
    """Load and format training data from JSONL."""
    data = []
    for line in Path(path).read_text().splitlines():
        if not line.strip(): continue
        try:
            item = json.loads(line)
            # Format as instruction-response pairs
            if item.get("title") and item.get("description"):
                data.append({
                    "instruction": f"Analyze this bug bounty finding and provide classification, CVSS score, impact assessment, and remediation:\n\n{item['title']}\n{item.get('description','')[:500]}",
                    "output": f"Severity: {item.get('severity','unknown').upper()}\nType: {item.get('vuln_type','Security Finding')}\nImpact: {item.get('impact','See description')}\nRemediation: {item.get('remediation','Patch the affected component')}"
                })
        except json.JSONDecodeError:
            pass
    return data

def main():
    parser = argparse.ArgumentParser(description="Fine-tune model on bug bounty data")
    parser.add_argument("--base",    default="unsloth/Qwen2.5-14B-Instruct", help="Base model")
    parser.add_argument("--dataset", required=True, help="Training JSONL file")
    parser.add_argument("--output",  default="model/checkpoints/bbhunter-v1")
    parser.add_argument("--epochs",  type=int, default=3)
    parser.add_argument("--batch",   type=int, default=2)
    parser.add_argument("--lr",      type=float, default=2e-4)
    args = parser.parse_args()

    print(f"[*] Loading dataset from {args.dataset}...")
    data = load_dataset_from_jsonl(args.dataset)
    print(f"[✓] {len(data)} training examples")

    try:
        from unsloth import FastLanguageModel
        from trl import SFTTrainer
        from transformers import TrainingArguments
        from datasets import Dataset
    except ImportError:
        print("""
[!] Unsloth not installed. Install with:
    pip install unsloth transformers datasets trl

For Apple Silicon (MLX), use model/training/finetune_mlx.py instead.
""")
        return

    print(f"[*] Loading base model: {args.base}")
    model, tokenizer = FastLanguageModel.from_pretrained(
        model_name=args.base,
        max_seq_length=2048,
        load_in_4bit=True,  # QLoRA 4-bit quantization
    )

    model = FastLanguageModel.get_peft_model(
        model,
        r=16, target_modules=["q_proj","k_proj","v_proj","o_proj"],
        lora_alpha=16, lora_dropout=0,
    )

    def format_example(ex):
        return {"text": f"### Instruction:\n{ex['instruction']}\n\n### Response:\n{ex['output']}<|end|>"}

    dataset = Dataset.from_list(data).map(format_example)

    trainer = SFTTrainer(
        model=model, tokenizer=tokenizer,
        train_dataset=dataset,
        dataset_text_field="text",
        max_seq_length=2048,
        args=TrainingArguments(
            output_dir=args.output,
            num_train_epochs=args.epochs,
            per_device_train_batch_size=args.batch,
            learning_rate=args.lr,
            logging_steps=10,
            save_steps=100,
            warmup_steps=5,
            report_to="none",
        ),
    )

    print(f"[*] Training for {args.epochs} epoch(s)...")
    trainer.train()
    model.save_pretrained(args.output)
    tokenizer.save_pretrained(args.output)
    print(f"[✓] Model saved → {args.output}")
    print(f"    Run: python model/inference/run.py --model {args.output}")

if __name__ == "__main__":
    main()

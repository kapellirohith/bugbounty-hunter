#!/usr/bin/env python3
"""
run.py — Model Inference Server
Runs the fine-tuned bug bounty model for analysis.

Usage:
  python model/inference/run.py --model model/checkpoints/bbhunter-v1 --interactive
  python model/inference/run.py --model model/checkpoints/bbhunter-v1 \
    --prompt "Analyze: IDOR at /api/users/{id}"
"""
import argparse, sys

def main():
    parser = argparse.ArgumentParser(description="Bug bounty model inference")
    parser.add_argument("--model", required=True, help="Path to fine-tuned model")
    parser.add_argument("--prompt", "-p", help="Single prompt to run")
    parser.add_argument("--interactive", "-i", action="store_true")
    parser.add_argument("--max-tokens", type=int, default=512)
    args = parser.parse_args()

    try:
        from transformers import AutoModelForCausalLM, AutoTokenizer
        import torch
    except ImportError:
        print("[!] Install transformers: pip install transformers torch")
        sys.exit(1)

    print(f"[*] Loading model from {args.model}...")
    try:
        tokenizer = AutoTokenizer.from_pretrained(args.model)
        model = AutoModelForCausalLM.from_pretrained(args.model, torch_dtype="auto", device_map="auto")
        model.eval()
        print("[✓] Model loaded")
    except Exception as e:
        print(f"[!] Failed to load model: {e}\n    Run training first: python model/training/finetune.py")
        sys.exit(1)

    def infer(prompt: str) -> str:
        fmt = f"### Instruction:\n{prompt}\n\n### Response:\n"
        inputs = tokenizer(fmt, return_tensors="pt").to(model.device)
        with torch.no_grad():
            out = model.generate(**inputs, max_new_tokens=args.max_tokens,
                                 temperature=0.3, do_sample=True, pad_token_id=tokenizer.eos_token_id)
        return tokenizer.decode(out[0][inputs.input_ids.shape[1]:], skip_special_tokens=True)

    if args.prompt:
        print(infer(args.prompt))
    elif args.interactive:
        print("[*] Interactive mode. Ctrl+C to exit.\n")
        while True:
            try:
                p = input("Finding > ").strip()
                if p: print("\n" + infer(p) + "\n")
            except KeyboardInterrupt:
                break

if __name__ == "__main__":
    main()

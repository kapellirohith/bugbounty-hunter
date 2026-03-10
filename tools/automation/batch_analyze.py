#!/usr/bin/env python3
"""
batch_analyze.py — Batch Finding Analyzer
Analyze multiple findings at once using local AI.

Usage:
  python tools/automation/batch_analyze.py --input findings.txt --output analysis.json
  python tools/automation/batch_analyze.py --nuclei results/nuclei.txt
"""
import json, argparse, urllib.request, time
from pathlib import Path

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen3:14b"

SYSTEM = """You are an expert bug bounty hunter. For each finding, respond with ONLY valid JSON:
{
  "severity": "critical|high|medium|low|info",
  "vuln_type": "string",
  "cwe": "CWE-XXX",
  "cvss": "X.X",
  "exploitable": true/false,
  "false_positive_likelihood": "low|medium|high",
  "impact": "one sentence",
  "remediation": "one sentence"
}"""

def analyze(finding: str) -> dict:
    payload = json.dumps({"model": MODEL, "stream": False,
        "messages": [{"role": "system", "content": SYSTEM},
                     {"role": "user", "content": f"Analyze: {finding}"}]}).encode()
    req = urllib.request.Request(OLLAMA_URL, data=payload,
          headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            content = json.loads(r.read())["message"]["content"].strip()
            content = content.replace("```json","").replace("```","").strip()
            return json.loads(content)
    except Exception as e:
        return {"error": str(e), "finding": finding}

def main():
    parser = argparse.ArgumentParser(description="Batch analyze findings with AI")
    parser.add_argument("--input",   "-i", help="Text file, one finding per line")
    parser.add_argument("--nuclei",  "-n", help="Nuclei JSONL output")
    parser.add_argument("--output",  "-o", default="analysis.json")
    parser.add_argument("--model",   "-m", default=MODEL)
    args = parser.parse_args()

    findings = []
    if args.input:
        findings = [l.strip() for l in Path(args.input).read_text().splitlines() if l.strip()]
    elif args.nuclei:
        for line in Path(args.nuclei).read_text().splitlines():
            try:
                item = json.loads(line)
                findings.append(f"{item.get('info',{}).get('name','')} at {item.get('matched-at','')}")
            except: pass
    else:
        print("Provide --input or --nuclei"); return

    print(f"[*] Analyzing {len(findings)} findings with {args.model}...")
    results = []
    for i, f in enumerate(findings, 1):
        print(f"  [{i}/{len(findings)}] {f[:70]}...", end="", flush=True)
        r = analyze(f)
        r["finding"] = f
        results.append(r)
        status = r.get("severity","?").upper()
        fp = r.get("false_positive_likelihood","?")
        print(f" → {status} (FP: {fp})")
        time.sleep(0.5)

    Path(args.output).write_text(json.dumps(results, indent=2))
    print(f"\n[✓] Saved {len(results)} analyses → {args.output}")

    # Summary
    from collections import Counter
    sevs = Counter(r.get("severity","unknown") for r in results if "error" not in r)
    print("\nSummary:")
    for sev in ["critical","high","medium","low","info"]:
        if sevs[sev]: print(f"  {sev.upper():10} {sevs[sev]}")

if __name__ == "__main__":
    main()

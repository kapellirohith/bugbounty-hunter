# API Reference

This document covers the internal Python APIs for the Bug Bounty Hunter framework.
Useful if you want to build on top of or extend the toolkit.

## Module: scripts.recon

### `full_recon.ReconConfig`
Configuration dataclass for the recon pipeline.

```python
from scripts.recon.full_recon import ReconConfig, ReconResult

config = ReconConfig(
    target="example.com",
    output_dir=Path("results/example.com"),
    passive=True,           # Passive mode (no direct scanning)
    active=False,           # Active mode (port scan, etc.)
    threads=20,
    skip_screenshots=False,
    skip_nuclei=False,
)
```

### `full_recon.enumerate_subdomains(cfg, result, logger)`
Runs subdomain enumeration using all available tools.
Returns `(Path, set[str])` — the subdomain file path and set of subdomains found.

### `full_recon.probe_http(cfg, subdomain_file, result, logger)`
Probes all subdomains for live HTTP services using HTTPx.
Returns `Path` — the live hosts file.

## Module: tools.ai

### `assistant.query_ollama(prompt, model, system)`
Send a prompt to a local Ollama instance.

```python
from tools.ai.assistant import query_ollama

response = query_ollama(
    prompt="Analyze this IDOR finding...",
    model="qwen3:14b",
    system="You are an expert bug bounty hunter..."
)
print(response)
```

## Module: scripts.scope

### `check_scope.check(url, program_key)`
Check if a URL is in scope for a bug bounty program.

```python
from scripts.scope.check_scope import check

result = check("https://api.example.com", program_key=None)
# Returns: {"host": "api.example.com", "url": "...", "matches": [...]}
```

## Extending the Framework

### Adding a New Recon Stage

```python
def my_custom_stage(cfg: ReconConfig, result: ReconResult, logger) -> None:
    """My custom recon stage."""
    logger.info("\n━━━  My Custom Stage  ━━━")
    # ... your code ...
    result.custom_data = []  # Add to result

# Call it in main() after existing stages
my_custom_stage(cfg, result, logger)
```

### Adding a New AI Command

```python
# In tools/ai/assistant.py, add to COMMAND_PROMPTS:
COMMAND_PROMPTS["/mycommand"] = """Your prompt template here.
Finding: {input}"""
```

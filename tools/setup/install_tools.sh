#!/bin/bash
# install_tools.sh — One-command tool installer
# Bug Bounty Hunter | github.com/kapellirohith/bugbounty-hunter
set -e
GREEN='\033[0;32m'; YELLOW='\033[1;33m'; RED='\033[0;31m'; NC='\033[0m'; BOLD='\033[1m'
ok()   { echo -e "  ${GREEN}✓${NC}  $1"; }
warn() { echo -e "  ${YELLOW}⚠${NC}  $1"; }
fail() { echo -e "  ${RED}✗${NC}  $1"; }
info() { echo -e "  ${BOLD}→${NC}  $1"; }

echo -e "\n${GREEN}╔══════════════════════════════════════════════╗"
echo    "║   Bug Bounty Hunter — Tool Installer v1.0   ║"
echo -e "╚══════════════════════════════════════════════╝${NC}\n"

# ── Check Go ──
if ! command -v go &>/dev/null; then
    fail "Go not installed. Install from https://go.dev/dl/ then re-run."
    echo "     Quick install (Linux/macOS):"
    echo "       wget https://go.dev/dl/go1.22.0.linux-amd64.tar.gz"
    echo "       tar -C /usr/local -xzf go1.22.0.linux-amd64.tar.gz"
    echo "       echo 'export PATH=\$PATH:/usr/local/go/bin' >> ~/.zshrc"
    exit 1
fi
ok "Go $(go version | awk '{print $3}')"

# Add Go bin to PATH if not already there
export PATH="$PATH:$(go env GOPATH)/bin"

install_go() {
    local pkg=$1 name=$2
    info "Installing $name..."
    if go install "${pkg}@latest" 2>/dev/null; then ok "$name"; else warn "$name failed (skipping)"; fi
}

echo -e "\n${BOLD}Recon Tools:${NC}"
install_go "github.com/projectdiscovery/subfinder/v2/cmd/subfinder" "Subfinder"
install_go "github.com/projectdiscovery/httpx/cmd/httpx"             "HTTPx"
install_go "github.com/projectdiscovery/nuclei/v3/cmd/nuclei"        "Nuclei"
install_go "github.com/projectdiscovery/katana/cmd/katana"           "Katana"
install_go "github.com/projectdiscovery/dnsx/cmd/dnsx"               "DNSx"
install_go "github.com/projectdiscovery/naabu/v2/cmd/naabu"          "Naabu (port scanner)"
install_go "github.com/owasp-amass/amass/v4/..."                     "Amass"

echo -e "\n${BOLD}Fuzzing & Discovery:${NC}"
install_go "github.com/ffuf/ffuf/v2"                                  "ffuf"
install_go "github.com/tomnomnom/waybackurls"                         "Waybackurls"
install_go "github.com/lc/gau/v2/cmd/gau"                            "GAU (Get All URLs)"
install_go "github.com/tomnomnom/anew"                                "Anew (dedup)"
install_go "github.com/tomnomnom/qsreplace"                           "QSReplace"

echo -e "\n${BOLD}Screenshots & Reporting:${NC}"
install_go "github.com/sensepost/gowitness"                           "Gowitness (screenshots)"

echo -e "\n${BOLD}Utilities:${NC}"
install_go "github.com/tomnomnom/httprobe"                            "httprobe"
install_go "github.com/jaeles-project/gospider"                       "GoSpider"

# ── Update Nuclei templates ──
if command -v nuclei &>/dev/null; then
    info "Updating Nuclei templates..."
    nuclei -update-templates -silent 2>/dev/null && ok "Nuclei templates updated"
fi

# ── Python packages ──
echo -e "\n${BOLD}Python Packages:${NC}"
if pip install -r requirements.txt -q 2>/dev/null; then ok "Python requirements installed"
else warn "pip install failed — try: pip install -r requirements.txt --break-system-packages"; fi

# ── Ollama ──
echo -e "\n${BOLD}AI Tools:${NC}"
if command -v ollama &>/dev/null; then
    ok "Ollama $(ollama --version 2>/dev/null | head -1)"
    info "Pulling recommended model (qwen3:14b)..."
    ollama pull qwen3:14b 2>/dev/null && ok "qwen3:14b ready" || warn "Model pull failed"
else
    warn "Ollama not installed. Install from https://ollama.com"
    echo "       macOS: brew install ollama"
    echo "       Linux: curl -fsSL https://ollama.com/install.sh | sh"
fi

# ── SecLists (optional) ──
echo -e "\n${BOLD}Wordlists:${NC}"
if [ ! -d "$HOME/SecLists" ]; then
    info "Cloning SecLists (~300MB)..."
    git clone --depth 1 https://github.com/danielmiessler/SecLists.git "$HOME/SecLists" 2>/dev/null \
        && ok "SecLists → $HOME/SecLists" || warn "SecLists clone failed (optional)"
else
    ok "SecLists already present at $HOME/SecLists"
fi

# ── Summary ──
echo -e "\n${GREEN}╔══════════════════════════════════════════════╗"
echo    "║            Installation Complete!           ║"
echo -e "╚══════════════════════════════════════════════╝${NC}"
echo ""
echo "  Quick start:"
echo "    python scripts/recon/full_recon.py --target example.com --passive"
echo "    python tools/ai/assistant.py"
echo ""
echo -e "  ${RED}⚠  Only test systems you are authorized to test.${NC}\n"

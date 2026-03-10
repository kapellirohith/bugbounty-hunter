FROM python:3.11-slim

LABEL maintainer="Kapelli Rohith <github.com/kapellirohith>"
LABEL description="Bug Bounty Hunter Framework"
LABEL version="1.0.0"

# Install Go for tool compilation
RUN apt-get update && apt-get install -y --no-install-recommends \
    wget curl git nmap \
    && rm -rf /var/lib/apt/lists/*

# Install Go
ARG GO_VERSION=1.22.0
RUN wget -q https://go.dev/dl/go${GO_VERSION}.linux-amd64.tar.gz \
    && tar -C /usr/local -xzf go${GO_VERSION}.linux-amd64.tar.gz \
    && rm go${GO_VERSION}.linux-amd64.tar.gz
ENV PATH="/usr/local/go/bin:$PATH"
ENV GOPATH="/root/go"
ENV PATH="$GOPATH/bin:$PATH"

WORKDIR /app

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Install Go tools
RUN go install github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest 2>/dev/null || true
RUN go install github.com/projectdiscovery/httpx/cmd/httpx@latest 2>/dev/null || true
RUN go install github.com/projectdiscovery/nuclei/v3/cmd/nuclei@latest 2>/dev/null || true
RUN go install github.com/ffuf/ffuf/v2@latest 2>/dev/null || true
RUN nuclei -update-templates 2>/dev/null || true

COPY . .

RUN mkdir -p results

ENTRYPOINT ["python"]
CMD ["tools/setup/wizard.py"]

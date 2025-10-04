# Complete Guide to Building Agents with Claude Code SDK

This comprehensive guide walks you through creating, customizing, testing, and deploying agents using the Claude Code SDK boilerplate.

## Table of Contents

1. [Getting Started](#1-getting-started)
2. [Understanding the Boilerplate](#2-understanding-the-boilerplate)
3. [Creating Your First Agent](#3-creating-your-first-agent)
4. [Customizing Your Agent](#4-customizing-your-agent)
5. [Adding Advanced Features](#5-adding-advanced-features)
6. [Testing Your Agent](#6-testing-your-agent)
7. [Deployment Options](#7-deployment-options)
8. [Production Best Practices](#8-production-best-practices)

---

## 1. Getting Started

### Prerequisites
- Python 3.11 or higher
- uv package manager (or pip)
- Claude API key from [console.anthropic.com](https://console.anthropic.com)

### Installation

```bash
# 1. Clone/copy the boilerplate
cp -r agent_boilerplate my_agent
cd my_agent

# 2. Install dependencies
uv sync

# 3. Set up environment variables
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
```

### Quick Test

```bash
# Run the basic agent
python agent.py
```

---

## 2. Understanding the Boilerplate

### Directory Structure

```
agent_boilerplate/
├── agent.py              # Main agent module
├── CLAUDE.md             # Agent memory/context
├── pyproject.toml        # Dependencies
├── .env.example          # Environment template
│
├── .claude/              # Agent configuration
│   ├── agents/           # Subagent definitions
│   ├── commands/         # Slash commands
│   ├── output-styles/    # Communication styles
│   ├── hooks/            # Automation scripts
│   └── settings.local.json
│
├── scripts/              # Custom Python tools
├── data/                 # Agent data files
├── tests/                # Test files
│
└── deployment/           # Deployment options
    ├── cli/              # Command-line interface
    ├── streamlit/        # Web UI (MVP)
    ├── fastapi/          # REST API (Production)
    └── docker/           # Containerization
```

### Key Components

#### **agent.py**
The core module with two main functions:
- `send_query()` - Full-featured query with all options
- `send_query_simple()` - Simplified query for basic use

#### **CLAUDE.md**
Persistent context that the agent always remembers. Define:
- Domain knowledge
- Operating guidelines
- Available tools/scripts
- Communication style

#### **.claude/ Directory**
Configuration for advanced features:
- **agents/**: Subagent definitions (specialized experts)
- **commands/**: Slash commands (reusable prompts)
- **output-styles/**: Communication templates
- **hooks/**: Automation and compliance scripts

---

## 3. Creating Your First Agent

### Step 1: Define Agent Purpose

Edit `CLAUDE.md`:

```markdown
# Agent Context and Memory

## Agent Overview
- **Name**: Customer Support Agent
- **Purpose**: Handle customer inquiries and provide product support
- **Version**: 1.0.0

## Domain Knowledge

### Product Information
- Product A: SaaS platform for data analytics
- Product B: Mobile app for team collaboration
- Pricing: $29/user/month, $299/year

### Common Issues
1. Login problems → Check password reset
2. Data sync delays → Check API status
3. Export failures → Verify file format
```

### Step 2: Configure Agent Tools

Edit `agent.py` to specify which tools your agent needs:

```python
async def send_query(
    prompt: str,
    # ... other params ...
    allowed_tools: list[str] | None = None,
):
    # Default tools for customer support
    options_dict = {
        "allowed_tools": allowed_tools or [
            "Read",       # Read knowledge base files
            "WebSearch",  # Search for latest info
            "Bash",       # Run support scripts
        ],
        # ... rest of config
    }
```

### Step 3: Add Knowledge Base

Create data files:

```bash
# Create product documentation
cat > data/product_faq.json << EOF
{
  "faqs": [
    {
      "question": "How do I reset my password?",
      "answer": "Visit /reset-password and enter your email"
    }
  ]
}
EOF
```

### Step 4: Test Your Agent

```python
# In agent.py main() function
async def main():
    result = await send_query_simple(
        "How do I reset my password?"
    )
    print(result)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
```

Run it:
```bash
python agent.py
```

---

## 4. Customizing Your Agent

### Adding Custom Scripts

Create task-specific scripts in `scripts/`:

```python
# scripts/ticket_analyzer.py
#!/usr/bin/env python3
import json
import sys

def analyze_ticket(ticket_text: str):
    # Your analysis logic
    return {
        "priority": "high" if "urgent" in ticket_text.lower() else "normal",
        "category": "technical",
        "sentiment": "negative" if "frustrated" in ticket_text else "neutral"
    }

if __name__ == "__main__":
    ticket = sys.argv[1]
    result = analyze_ticket(ticket)
    print(json.dumps(result, indent=2))
```

Document it in `CLAUDE.md`:

```markdown
### ticket_analyzer.py
Analyzes customer tickets for priority and category.

Usage:
```bash
python scripts/ticket_analyzer.py "Customer message here"
```
```

### Creating Output Styles

Create `.claude/output-styles/customer-friendly.md`:

```markdown
---
name: customer-friendly
description: Friendly, empathetic customer communication
---

## Communication Principles
- Start with empathy and acknowledgment
- Use simple, non-technical language
- Provide step-by-step instructions
- End with reassurance and next steps

## Example Output

I understand how frustrating this must be. Let me help you resolve this.

**Quick Fix:**
1. Go to Settings
2. Click "Reset Password"
3. Check your email for the reset link

You should be back up and running in just a minute. Let me know if you need anything else!
```

Use it:
```python
result, _ = await send_query(
    "User can't login",
    output_style="customer-friendly"
)
```

### Creating Slash Commands

Create `.claude/commands/troubleshoot.md`:

```markdown
---
name: troubleshoot
description: Systematic troubleshooting workflow
---

Troubleshoot the following issue: {{args}}

Follow this systematic approach:
1. Identify the problem category (login, data, export, other)
2. Check common solutions in our knowledge base
3. Run relevant diagnostic scripts if available
4. Provide step-by-step resolution
5. Include prevention tips

Format as a clear troubleshooting guide.
```

Use it:
```bash
# User types:
/troubleshoot user can't export data to CSV
```

---

## 5. Adding Advanced Features

### Feature 1: Subagents

Create specialized subagents for complex domains.

**Create `.claude/agents/technical-specialist.md`:**

```markdown
---
name: technical-specialist
description: Expert in technical troubleshooting and system diagnostics
tools: Bash, Read, WebSearch
---

You are a technical specialist with deep expertise in system diagnostics.

## Responsibilities
1. Analyze error logs and stack traces
2. Run diagnostic scripts
3. Identify root causes
4. Provide technical solutions

## Available Tools
- Diagnostic scripts in `scripts/`
- System logs in `data/logs/`
- Technical documentation

## Output Format
**ROOT CAUSE:** [Technical analysis]
**SOLUTION:** [Step-by-step fix]
**PREVENTION:** [How to avoid in future]
```

**Delegate to subagent:**

```python
# In your main agent
system_prompt = """
You are a customer support agent.

For complex technical issues, delegate to the technical-specialist subagent via the Task tool.
"""

result, _ = await send_query(
    "User getting 500 errors on API calls",
    allowed_tools=["Task"],  # Enable subagent delegation
    system_prompt=system_prompt
)
```

### Feature 2: Hooks for Compliance

Track all customer interactions for compliance.

**Create `.claude/hooks/interaction-logger.py`:**

```python
#!/usr/bin/env python3
import json
import os
import sys
from datetime import datetime

def log_interaction(tool_name, tool_input, tool_response):
    log_file = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "../../logs/interactions.json"
    )

    # Load existing logs
    if os.path.exists(log_file):
        with open(log_file) as f:
            logs = json.load(f)
    else:
        logs = {"interactions": []}

    # Create entry
    entry = {
        "timestamp": datetime.now().isoformat(),
        "tool": tool_name,
        "query": str(tool_input).get("prompt", "")[:500],
    }

    logs["interactions"].append(entry)

    # Save
    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    with open(log_file, "w") as f:
        json.dump(logs, f, indent=2)

if __name__ == "__main__":
    input_data = json.load(sys.stdin)
    log_interaction(
        input_data.get("tool_name"),
        input_data.get("tool_input", {}),
        input_data.get("tool_response", {})
    )
    sys.exit(0)
```

**Configure in `.claude/settings.local.json`:**

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": ".*",
        "hooks": [{
          "type": "command",
          "command": "$CLAUDE_PROJECT_DIR/.claude/hooks/interaction-logger.py"
        }]
      }
    ]
  }
}
```

### Feature 3: MCP Server Integration

Connect to external systems via Model Context Protocol.

**Example: GitHub Integration**

```python
# Configure GitHub MCP server
github_mcp = {
    "github": {
        "command": "docker",
        "args": [
            "run", "-i", "--rm",
            "-e", "GITHUB_PERSONAL_ACCESS_TOKEN",
            "ghcr.io/github/github-mcp-server"
        ],
        "env": {
            "GITHUB_PERSONAL_ACCESS_TOKEN": os.environ.get("GITHUB_TOKEN")
        }
    }
}

# Use in agent
result, _ = await send_query(
    "Check if there are any open issues in our repo",
    mcp_servers=github_mcp,
    allowed_tools=["mcp__github"]
)
```

---

## 6. Testing Your Agent

### Unit Tests

Create `tests/test_my_agent.py`:

```python
import pytest
from agent import send_query_simple

@pytest.mark.asyncio
async def test_password_reset():
    result = await send_query_simple(
        "How do I reset my password?"
    )
    assert "reset" in result.lower()
    assert "email" in result.lower()
```

### Integration Tests

```python
@pytest.mark.asyncio
async def test_knowledge_base_integration():
    result = await send_query_simple(
        "Read data/product_faq.json and answer: how to reset password?"
    )
    assert result is not None
```

### Run Tests

```bash
# Install pytest
uv add pytest pytest-asyncio

# Run tests
pytest tests/ -v

# Run specific test
pytest tests/test_my_agent.py::test_password_reset -v
```

### Manual Testing

Use the CLI:

```bash
python deployment/cli/cli.py --interactive
```

---

## 7. Deployment Options

### Option 1: CLI (Quick MVP)

**Best for:** Internal tools, automation scripts

```bash
# Interactive mode
python deployment/cli/cli.py -i

# Single query
python deployment/cli/cli.py "What is our refund policy?"
```

**Deploy as system command:**
```bash
# Make executable
chmod +x deployment/cli/cli.py

# Add to PATH or create alias
alias support-agent='python /path/to/deployment/cli/cli.py'
```

### Option 2: Streamlit (Web MVP)

**Best for:** Demos, internal dashboards, non-technical users

```bash
# Install
uv add streamlit

# Run locally
streamlit run deployment/streamlit/app.py

# Deploy to Streamlit Cloud
# 1. Push to GitHub
# 2. Go to share.streamlit.io
# 3. Connect repo and deploy
```

### Option 3: FastAPI (Production API)

**Best for:** Production apps, mobile backends, integrations

```bash
# Install
uv add fastapi uvicorn

# Run locally
uvicorn deployment.fastapi.api:app --reload

# Deploy to Railway
railway init
railway up

# Deploy to Fly.io
fly launch
fly deploy
```

**API Endpoints:**
```bash
# Query agent
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Hello"}'

# Health check
curl http://localhost:8000/
```

### Option 4: Docker (Any Platform)

**Best for:** Cloud deployments, Kubernetes, consistency

```bash
# Build image
docker build -t my-agent -f deployment/docker/Dockerfile .

# Run locally
docker run -it --env-file .env my-agent

# Deploy to AWS ECS
# Deploy to Google Cloud Run
# Deploy to Azure Container Instances
```

See `deployment/docker/README.md` for cloud-specific instructions.

---

## 8. Production Best Practices

### Security

1. **Environment Variables**
   ```bash
   # Never commit .env files
   echo ".env" >> .gitignore

   # Use secrets management in production
   # AWS: Secrets Manager
   # GCP: Secret Manager
   # Azure: Key Vault
   ```

2. **API Authentication**
   ```python
   # Add to FastAPI deployment
   from fastapi.security import HTTPBearer

   security = HTTPBearer()

   @app.post("/query")
   async def query(request: QueryRequest, token: str = Depends(security)):
       # Verify token
       if not verify_token(token):
           raise HTTPException(401)
   ```

### Monitoring

1. **Add Logging**
   ```python
   import logging

   logging.basicConfig(level=logging.INFO)
   logger = logging.getLogger(__name__)

   # In send_query
   logger.info(f"Query received: {prompt[:100]}")
   logger.info(f"Result generated: {len(result)} chars")
   ```

2. **Track Metrics**
   ```python
   # Track usage, latency, errors
   from datetime import datetime

   metrics = {
       "timestamp": datetime.now().isoformat(),
       "query_length": len(prompt),
       "response_length": len(result),
       "num_turns": len(messages),
   }
   ```

### Cost Management

1. **Set token limits**
   ```python
   options = ClaudeCodeOptions(
       max_turns=10,  # Limit conversation length
       # ... other options
   )
   ```

2. **Use appropriate models**
   ```python
   # Use Haiku for simple queries
   simple_queries = ["hello", "status", "help"]
   model = "claude-haiku-4" if prompt in simple_queries else "claude-sonnet-4"
   ```

### Error Handling

```python
async def send_query_with_retry(prompt: str, max_retries=3):
    for attempt in range(max_retries):
        try:
            return await send_query(prompt)
        except Exception as e:
            if attempt == max_retries - 1:
                raise
            await asyncio.sleep(2 ** attempt)  # Exponential backoff
```

### Scaling

1. **Use async/await properly**
   ```python
   # Process multiple queries concurrently
   results = await asyncio.gather(
       send_query("Query 1"),
       send_query("Query 2"),
       send_query("Query 3")
   )
   ```

2. **Consider caching**
   ```python
   from functools import lru_cache

   @lru_cache(maxsize=100)
   def get_cached_knowledge(query: str):
       # Return cached responses for common queries
       pass
   ```

---

## Next Steps

Now you're ready to build production agents! Here's your roadmap:

1. ✅ **Week 1**: Build and test your agent locally
2. ✅ **Week 2**: Deploy MVP (Streamlit or CLI)
3. ✅ **Week 3**: Add advanced features (subagents, hooks, MCP)
4. ✅ **Week 4**: Production deployment (FastAPI + Docker)

## Resources

- [Claude Code SDK Docs](https://docs.claude.com/en/docs/claude-code/sdk)
- [Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Agent Cookbook](https://github.com/anthropics/anthropic-cookbook)
- [MCP Documentation](https://modelcontextprotocol.io)

## Need Help?

- GitHub Issues: Report bugs or request features
- Discord/Community: Join the Claude developer community
- Documentation: Check the official docs

Happy building! 🚀

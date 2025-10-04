# Agent Requirements Template

Fill out this template with your requirements, then provide it to Claude Code using the quick-start prompt in `prompt.md`.

---

## 1. Agent Overview

### Basic Information
- **Agent Name**: [Your agent's name]
- **Version**: 1.0.0
- **Primary Purpose**: [One sentence describing what this agent does]
- **Industry/Domain**: [e.g., Healthcare, Finance, E-commerce, DevOps, etc.]

### Target Users
- **User Type**: [Technical / Non-technical / Mixed]
- **User Role**: [e.g., Customer support team, Data analysts, End customers, etc.]
- **Access Level**: [Internal only / External facing / Both]

---

## 2. Core Functionality

### Primary Tasks
List the top 3-5 tasks this agent must perform:

1. [Task 1 - e.g., "Answer customer questions about product features"]
2. [Task 2 - e.g., "Generate weekly sales reports"]
3. [Task 3 - e.g., "Monitor system logs for errors"]
4. [Task 4 - optional]
5. [Task 5 - optional]

### Autonomous Actions
What should the agent do automatically without asking?

- [ ] [Action 1 - e.g., "Search knowledge base for answers"]
- [ ] [Action 2 - e.g., "Analyze data files"]
- [ ] [Action 3 - e.g., "Generate reports"]
- [ ] [Other: ________________]

### Human Approval Required
What should require human confirmation before the agent proceeds?

- [ ] [Action 1 - e.g., "Sending emails to customers"]
- [ ] [Action 2 - e.g., "Making code changes"]
- [ ] [Action 3 - e.g., "Deleting data"]
- [ ] [Other: ________________]

---

## 3. Knowledge & Data

### Domain Knowledge
What does the agent need to know? List key concepts, guidelines, or information:

```
[Example:
- Product catalog and pricing
- Common troubleshooting procedures
- Company policies and guidelines
- Industry best practices
]
```

### Data Sources

#### Files/Documents
- [ ] JSON files - Purpose: [describe]
- [ ] CSV files - Purpose: [describe]
- [ ] Markdown/Text files - Purpose: [describe]
- [ ] PDFs - Purpose: [describe]
- [ ] Other: [specify]

Location: [e.g., "data/" directory, external API, database, etc.]

#### External Systems/APIs
List any external systems to integrate:

| System | Purpose | Authentication Required |
|--------|---------|------------------------|
| [e.g., GitHub] | [e.g., Access repositories] | [Yes/No - API token] |
| [e.g., Database] | [e.g., Query customer data] | [Yes/No - credentials] |
| [e.g., Slack] | [e.g., Send notifications] | [Yes/No - bot token] |

---

## 4. Technical Requirements

### Built-in Tools Needed
Check all that apply:

- [ ] **Read** - Read files and documents
- [ ] **Write** - Create new files
- [ ] **Edit** - Modify existing files
- [ ] **Bash** - Execute Python scripts and commands
- [ ] **WebSearch** - Search the internet for information
- [ ] **Task** - Delegate to specialized subagents

### Custom Python Scripts
Do you need custom scripts? If yes, describe:

1. **Script Name**: [e.g., data_analyzer.py]
   - **Purpose**: [e.g., Analyze CSV files and calculate metrics]
   - **Inputs**: [e.g., CSV file path, date range]
   - **Outputs**: [e.g., JSON with metrics]

2. **Script Name**: [optional]
   - **Purpose**:
   - **Inputs**:
   - **Outputs**:

### MCP Server Integrations
Need to connect to external systems? Check what you need:

- [ ] **GitHub** - For repository management
- [ ] **Git** - For local repository operations
- [ ] **Database** - Specify type: [PostgreSQL, MySQL, etc.]
- [ ] **Slack** - For team communication
- [ ] **Other**: [specify]

---

## 5. Agent Architecture

### Complexity Level
Choose one:

- [ ] **Simple** - Single agent, straightforward tasks
- [ ] **Moderate** - Single agent with multiple tools and scripts
- [ ] **Complex** - Multiple specialized subagents

### Subagents (if needed)
If you need specialized subagents, describe them:

1. **Subagent Name**: [e.g., data-analyst]
   - **Expertise**: [e.g., Statistical analysis and reporting]
   - **When to use**: [e.g., When user asks for data insights]
   - **Tools**: [e.g., Bash, Read]

2. **Subagent Name**: [optional]
   - **Expertise**:
   - **When to use**:
   - **Tools**:

### Output Styles
Do you need different communication styles?

- [ ] **Concise** - Brief, bullet-point responses (for: [audience])
- [ ] **Detailed** - Comprehensive, in-depth explanations (for: [audience])
- [ ] **Technical** - Technical jargon, detailed specs (for: [audience])
- [ ] **Executive** - KPI-focused, high-level (for: [audience])
- [ ] **Custom**: [describe your style and audience]

---

## 6. Governance & Compliance

### Audit & Logging
What needs to be tracked?

- [ ] **All queries** - Log every user question
- [ ] **Tool usage** - Track which tools are used
- [ ] **File changes** - Monitor all file writes/edits
- [ ] **API calls** - Log external API interactions
- [ ] **Custom**: [specify what to log]

### Rules & Guardrails
Are there specific rules the agent must follow?

```
[Example:
- Never delete customer data without explicit confirmation
- Always cite sources when providing information
- Escalate to human if confidence is below 80%
- Must comply with HIPAA/GDPR/other regulations
]
```

### Security Requirements

- [ ] **Input validation** - Sanitize user inputs
- [ ] **Output filtering** - Redact sensitive information
- [ ] **Access control** - Require authentication
- [ ] **Rate limiting** - Limit requests per user
- [ ] **Other**: [specify]

---

## 7. Deployment & Operations

### Deployment Method
How will users access this agent? (Check all that apply)

- [ ] **CLI** - Command-line interface for quick testing
- [ ] **Web UI (Streamlit)** - Browser-based interface (MVP)
- [ ] **REST API (FastAPI)** - API endpoints for integration (Production)
- [ ] **Docker** - Containerized deployment

### Timeline
- **MVP Needed By**: [Date or timeframe]
- **Production Ready By**: [Date or timeframe]

### Deployment Platform
Where will this run?

- [ ] **Local development** - Just my machine for now
- [ ] **Cloud - specific platform**: [e.g., Railway, Fly.io, AWS, GCP, Azure]
- [ ] **On-premise** - Our own servers
- [ ] **Not sure yet** - Need recommendations

### Scale & Performance

#### Expected Usage
- **Queries per day**: [Estimate - e.g., 100, 1000, 10000+]
- **Concurrent users**: [Max simultaneous users]
- **Peak times**: [When is usage highest?]

#### Performance Requirements
- **Response time**: [e.g., "Under 5 seconds", "Under 30 seconds", "No specific requirement"]
- **Availability**: [e.g., "Business hours only", "24/7", "Best effort"]

#### Budget Considerations
- **Monthly API budget**: [e.g., "$50", "$500", "No hard limit"]
- **Cost sensitivity**: [Low / Medium / High]
- **Model preference**: [e.g., "Use Haiku when possible", "Always use Sonnet", "Let agent decide"]

---

## 8. Example Interactions

Provide 3-5 example interactions showing how the agent should behave:

### Example 1
**User Input**:
```
[Example user query or command]
```

**Expected Agent Behavior**:
```
[What the agent should do - tools it uses, analysis it performs, etc.]
```

**Expected Output**:
```
[What the agent should respond with]
```

---

### Example 2
**User Input**:
```
[Example user query or command]
```

**Expected Agent Behavior**:
```
[What the agent should do]
```

**Expected Output**:
```
[What the agent should respond with]
```

---

### Example 3
**User Input**:
```
[Example user query or command]
```

**Expected Agent Behavior**:
```
[What the agent should do]
```

**Expected Output**:
```
[What the agent should respond with]
```

---

## 9. Success Criteria

How will you know the agent is working well?

### Functional Requirements
- [ ] [Requirement 1 - e.g., "Answers 90% of customer questions without escalation"]
- [ ] [Requirement 2 - e.g., "Generates reports in under 60 seconds"]
- [ ] [Requirement 3 - e.g., "Maintains conversation context across turns"]

### Quality Metrics
- **Accuracy**: [Target - e.g., "95% correct answers"]
- **Speed**: [Target - e.g., "Average response under 10 seconds"]
- **User Satisfaction**: [How measured - e.g., "Thumbs up/down feedback"]

---

## 10. Additional Context

### Inspiration
Are there any similar agents or systems you want to model after?

```
[Example:
- Like ChatGPT but specialized for our product
- Similar to GitHub Copilot but for data analysis
- Based on the research agent from the tutorial
]
```

### Constraints & Limitations
Any specific limitations or constraints to be aware of?

```
[Example:
- Must work offline (no WebSearch)
- Limited to internal data only (no external APIs)
- Must support multiple languages
- Needs to work on older Python versions
]
```

### Future Enhancements
Features you might want later but not in MVP:

```
[Example:
- Voice interface
- Mobile app integration
- Multi-language support
- Advanced analytics dashboard
]
```

---

## 📋 Checklist Before Submitting

Before providing this to Claude Code, make sure you've:

- [ ] Filled out sections 1-3 (Overview, Functionality, Data)
- [ ] Specified technical requirements in section 4
- [ ] Decided on architecture approach in section 5
- [ ] Considered governance needs in section 6
- [ ] Chosen deployment method in section 7
- [ ] Provided at least 3 example interactions in section 8
- [ ] Defined success criteria in section 9

---

**Ready to build?** Save this file and use the quick-start prompt from `prompt.md`!

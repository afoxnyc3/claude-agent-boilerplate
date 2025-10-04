# Agent Builder Prompt for Claude Code

Use this prompt to guide Claude Code in building a custom agent using this boilerplate through an interactive discovery process.

---

## 🎯 Main Discovery Prompt

Copy and paste this into Claude Code to start the interactive agent building process:

```markdown
# Agent Builder Session

I want to build a custom AI agent using the agent_boilerplate in this repository.

You are an expert agent architect. Your job is to guide me through building a production-ready agent tailored to my specific needs by asking clarifying questions and then customizing the boilerplate.

## Discovery Process

Please follow this structured discovery process:

### Phase 1: Understanding the Use Case (Ask me these questions)

1. **Domain & Purpose**
   - What is the primary purpose of this agent? (e.g., customer support, data analysis, content creation, DevOps automation)
   - What specific domain or industry is this for?
   - Who are the end users? (technical/non-technical, internal/external)

2. **Core Functionality**
   - What are the top 3-5 tasks this agent needs to perform?
   - What decisions or actions should the agent be able to make autonomously?
   - What tasks should require human approval?

3. **Data & Context**
   - What knowledge or data does the agent need access to?
   - Are there existing data sources, APIs, or systems it needs to integrate with?
   - What format is the data in? (JSON, CSV, databases, APIs, etc.)

### Phase 2: Technical Requirements (Ask me these questions)

4. **Tools & Capabilities**
   - Which built-in tools does it need? (WebSearch, Read, Write, Bash, etc.)
   - Do you need custom Python scripts? If so, for what purpose?
   - Are there external systems to integrate via MCP servers? (GitHub, databases, Slack, etc.)

5. **Complexity & Architecture**
   - Is this a single-agent system or do you need specialized subagents?
   - If subagents: What specialized domains/expertise areas?
   - Do you need different output styles for different audiences?

6. **Governance & Compliance**
   - Do you need audit logging or compliance tracking?
   - Are there specific rules or guardrails the agent must follow?
   - What should be tracked or logged? (queries, file changes, tool usage)

### Phase 3: Deployment & Operations (Ask me these questions)

7. **Deployment Target**
   - How will this agent be accessed? (CLI, Web UI, API, all of the above)
   - What's your timeline? (MVP in days, production in weeks/months)
   - What's your preferred deployment platform? (local, cloud, specific service)

8. **Scale & Performance**
   - Expected usage volume? (queries per day/hour)
   - Response time requirements? (seconds vs minutes acceptable)
   - Budget considerations for API costs?

## Your Task After Discovery

After I answer your questions:

1. **Summarize** what you understood about my requirements
2. **Propose** a specific architecture and configuration
3. **Ask for confirmation** before making changes
4. **Customize the boilerplate** by:
   - Writing the CLAUDE.md with my domain knowledge
   - Creating custom scripts in scripts/
   - Setting up any needed subagents in .claude/agents/
   - Creating relevant slash commands in .claude/commands/
   - Configuring appropriate output styles in .claude/output-styles/
   - Setting up hooks if needed in .claude/hooks/
   - Modifying agent.py configuration
   - Creating example data files in data/
   - Writing domain-specific tests
   - Updating README.md with my specific use case

5. **Provide** setup instructions specific to my agent

## Important Guidelines

- Ask questions ONE PHASE AT A TIME (don't overwhelm me)
- Ask follow-up questions if my answers are vague
- Suggest options if I'm unsure
- Keep the conversation focused and efficient
- Reference specific boilerplate files when explaining customizations

Let's start with Phase 1. Ask me the first set of questions about my use case.
```

---

## 🚀 Quick-Start Prompt (For When You Already Know What You Need)

If you've already filled out `agent_requirements_template.md`, use this instead:

```markdown
# Build My Custom Agent

I want to customize the agent_boilerplate for my specific use case. I've documented my requirements in `agent_requirements_template.md`.

Please:
1. Read my requirements from `agent_requirements_template.md`
2. Ask clarifying questions about anything unclear or incomplete
3. Propose a detailed architecture and configuration
4. Wait for my confirmation
5. Customize the boilerplate to match all my requirements
6. Provide setup and testing instructions

Let's build this agent!
```

---

## 💡 Usage Tips

### First Time Builder?
- Use the **Main Discovery Prompt** above
- Let Claude Code guide you through each phase
- Don't worry if you don't have all answers - Claude Code will help

### Know What You Want?
- Fill out `agent_requirements_template.md` first
- Use the **Quick-Start Prompt** above
- Saves time with focused customization

### Iterative Development?
- Start with the discovery prompt for MVP
- Test and validate
- Come back and ask Claude Code to add more features incrementally

---

## 📝 Example Conversation Flow

**You:**
```
[Paste Main Discovery Prompt]
```

**Claude Code:**
```
I'll help you build your custom agent! Let's start with Phase 1.

**Domain & Purpose:**
What is the primary purpose of this agent? Some common use cases:
- Customer support/helpdesk
- Data analysis and reporting
- Content creation/editing
- DevOps/system monitoring
- Research assistant
- Sales/marketing automation
- Other?

Tell me about your specific use case.
```

**You:**
```
I need a data analysis agent for our marketing team. It should analyze
campaign performance data and generate weekly reports.
```

**Claude Code:**
```
Great! A data analysis agent for marketing. Let me understand more:

2. Who are the end users?
   - Will this be used by technical data analysts or non-technical marketers?
   - Is this for a specific person/team or company-wide?

3. What are the specific analysis tasks? For example:
   - Calculate ROI and conversion rates
   - Identify top-performing campaigns
   - Detect anomalies or trends
   - Generate visualizations
   - Compare period-over-period performance

Which of these matter most, or are there other tasks?
```

---

## 🎨 What Claude Code Will Build For You

After the discovery process, Claude Code will customize:

### Core Agent Files
- ✅ **CLAUDE.md** - Your domain knowledge and context
- ✅ **agent.py** - Configured with your tools and settings
- ✅ **README.md** - Updated with your specific use case

### Custom Tools & Scripts
- ✅ **scripts/** - Python tools for your specific tasks
- ✅ **data/** - Example data files in your format

### Advanced Features (if needed)
- ✅ **.claude/agents/** - Specialized subagents
- ✅ **.claude/commands/** - Your custom slash commands
- ✅ **.claude/output-styles/** - Communication templates
- ✅ **.claude/hooks/** - Audit and compliance automation

### Deployment Setup
- ✅ **deployment/** - Configured for your preferred deployment method
- ✅ **tests/** - Domain-specific test cases
- ✅ **Documentation** - Setup and usage instructions

---

## 🔄 Iterating on Your Agent

After the initial build:

```markdown
I want to add [new feature/capability] to my agent.

[Describe what you want to add]

Please update the necessary files and explain what changed.
```

Or:

```markdown
My agent is working but I want to improve [specific aspect].

Current behavior: [describe]
Desired behavior: [describe]

What changes do you recommend?
```

---

Ready to build your agent? Copy the appropriate prompt above and start the conversation with Claude Code!

# CLI Deployment

Command-line interface for quick agent interaction.

## Usage

### Interactive Mode
```bash
python deployment/cli/cli.py --interactive
```

Or simply:
```bash
python deployment/cli/cli.py
```

### Single Query Mode
```bash
python deployment/cli/cli.py "What is the weather like today?"
```

### With Output Style
```bash
python deployment/cli/cli.py -s concise "Analyze the data in data/example.json"
```

## Features
- ✅ Interactive chat mode
- ✅ Single query execution
- ✅ Output style selection
- ✅ Conversation history in interactive mode
- ✅ Easy testing and debugging

## Installation
No additional dependencies required beyond the base agent.

## Best For
- Local development and testing
- Quick prototyping
- System administration tasks
- Automation scripts

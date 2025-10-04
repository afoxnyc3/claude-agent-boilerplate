# Streamlit Deployment

Web-based UI for agent interaction - perfect for MVPs and demos.

## Installation

```bash
# Install Streamlit
uv add streamlit

# Or with pip
pip install streamlit
```

## Usage

### Local Development
```bash
streamlit run deployment/streamlit/app.py
```

The app will open at `http://localhost:8501`

### Deploy to Streamlit Cloud

1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repository
4. Select `deployment/streamlit/app.py` as the main file
5. Add your `ANTHROPIC_API_KEY` to Secrets

**Secrets Configuration:**
```toml
# .streamlit/secrets.toml
ANTHROPIC_API_KEY = "your_key_here"
```

## Features
- ✅ Chat-based interface
- ✅ Conversation history
- ✅ Output style selection
- ✅ Clear conversation button
- ✅ Responsive design
- ✅ One-click cloud deployment

## Customization

Edit `app.py` to:
- Change UI theme and styling
- Add file upload functionality
- Display agent activity logs
- Show cost/token usage
- Add authentication

## Best For
- Quick MVPs
- Client demos
- Internal tools
- Non-technical users

# Mistral AI Bot - Streamlit Web App

A beautiful web interface for interacting with Mistral AI using Streamlit.

## Features

- 🎨 Modern, responsive web interface
- 💬 Real-time chat with Mistral AI
- 📊 Adjustable model parameters (temperature, max tokens)
- 🔄 Chat history management
- 🚀 Easy deployment to Streamlit Cloud

## Files

- `streamlit_app.py` - Streamlit web application
- `mistral_bot.py` - Console-based chatbot
- `.streamlit/config.toml` - Streamlit configuration
- `requirements.txt` - Python dependencies
- `README.md` - Documentation

## Local Development

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set API key** (optional, already set in code)
   ```bash
   $env:MISTRAL_API_KEY="your-key"
   ```

3. **Run the app**
   ```bash
   streamlit run streamlit_app.py
   ```

The app will open at `http://localhost:8501`

## Deployment to Streamlit Cloud

1. Push code to GitHub repository
2. Go to [Streamlit Cloud](https://share.streamlit.io/)
3. Sign up with GitHub
4. Click "New app"
5. Select your repository and main file (`streamlit_app.py`)
6. Add secrets in Settings:
   - `MISTRAL_API_KEY`: your-key-here

## Usage

1. Select your preferred model from the sidebar
2. Adjust temperature and max tokens as needed
3. Type your message in the chat input box
4. Wait for the bot's response
5. Continue the conversation naturally

## Tips

- **Temperature**: Low values (0.1-0.3) for factual answers, high values (0.7-1.0) for creative responses
- **Max Tokens**: Increase for longer responses, decrease for concise answers
- **Model Selection**: Use `mistral-large-latest` for complex tasks

## Requirements

- Python 3.8+
- Mistral API key (from [Mistral AI Console](https://console.mistral.ai/))
- Streamlit
- mistralai library

## Support

For issues or questions, check the [GitHub repository](https://github.com/shwetasirohi07/aibot)

# Mistral AI Bot

A simple chatbot powered by Mistral AI's language models.

## Setup

1. **Virtual Environment** (already created)
   - The virtual environment is set up in the `venv` folder
   - Activate it: `.\venv\Scripts\Activate.ps1`

2. **Install Dependencies**
   ```bash
   pip install mistralai
   ```

3. **API Key Configuration**
   - Set your Mistral API key as an environment variable:
     ```bash
     $env:MISTRAL_API_KEY="your-api-key-here"
     ```
   - Or update the hardcoded API key in `mistral_bot.py`

## Running the Bot

```bash
python mistral_bot.py
```

## Usage

- Type your message and press Enter
- The bot will respond using the Mistral AI model
- Type `clear` to reset conversation history
- Type `exit` or `quit` to end the conversation

## Features

- ✅ Interactive chatbot interface
- ✅ Conversation history support
- ✅ Uses Mistral Large model
- ✅ Error handling for API issues
- ✅ Simple command interface

## Files

- `mistral_bot.py` - Main bot application
- `venv/` - Python virtual environment
- `.env.example` - Configuration template
- `requirements.txt` - Python dependencies

## Requirements

- Python 3.8+
- mistralai library
- Valid Mistral API key

## Notes

- Keep your API key secure
- The bot maintains conversation history for context
- Each conversation message is stored in memory

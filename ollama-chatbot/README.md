# Ollama CLI Chatbot

A lightweight terminal-based chatbot powered by [Ollama](https://ollama.com/) with streaming responses, rolling conversation memory, and live persona switching.

## Features

- **Streaming output** — replies print token-by-token as they are generated
- **Conversation memory** — remembers the last `MAX_TURNS` exchanges (default: `10`)
- **Custom persona** — rename the assistant at runtime with `/persona`
- **Quick reset** — clear conversation history anytime with `/reset`
- **Graceful error handling** — failed prompts are removed from history automatically so the conversation stays clean

## Prerequisites

- **Python 3.8+**
- **[Ollama](https://ollama.com/)** installed and running locally
- A pulled Ollama model (by default this script uses `qwen-coder-best`, a custom local model name — you can replace it with any model you have pulled, e.g., `qwen2.5-coder` or `llama3.2`)

## Installation

1. Clone this repository and move into the project folder:

   ```bash
   git clone https://github.com/PS-googllerr99/genai-projects.git
   cd genai-projects/ollama-chatbot
   ```

2. Install the Python dependency:

   ```bash
   pip install -r requirements.txt
   ```

3. Make sure your model is available in Ollama:

   ```bash
   ollama list
   ```

   If you don't have `qwen-coder-best`, pull another model (for example `ollama pull qwen2.5-coder`) and update `MODEL` at the top of `chatbottt.py`.

## Usage

Run the chatbot from your terminal:

```bash
python chatbottt.py
```

### Commands

| Command | Description |
| --- | --- |
| `/persona` | Change the assistant's name (resets chat history) |
| `/reset` | Clear the conversation history |
| `/bye` | Exit the chatbot |

### Example Session

```text
Welcome to the chatbot! Type /reset to forget, /persona to change the assistant's name, and /bye to quit.
You: What is Python?
Me: Python is a high-level, interpreted programming language known for its readability and versatility...
You: /persona
Enter new name for the assistant: Atlas
Assistant name changed to Atlas. Chat history reset.
You: Who are you?
Atlas: I'm Atlas, a helpful assistant here to answer your questions!
You: /bye
Goodbye!
```

## Configuration

Edit the constants at the top of `chatbottt.py`:

| Constant | Default | Description |
| --- | --- | --- |
| `MODEL` | `"qwen-coder-best"` | Local Ollama model name |
| `assistant_name` | `"Me"` | Starting name for the assistant |
| `MAX_TURNS` | `10` | Number of user/assistant turn pairs kept in memory |

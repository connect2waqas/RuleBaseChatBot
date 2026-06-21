# RuleBaseChatBot

**LogicBot** is a deterministic, rule-based AI chatbot built as **Project 1** for [DecodeLabs](https://github.com/connect2waqas). It uses explicit if-else logic and a Python dictionary — no machine learning, no training data, and no hallucinations.

Same input always produces the same output.

## Features

- **Rule-based responses** — predefined commands mapped to fixed replies
- **Case-insensitive matching** — `Hello`, `hello`, and `HELLO` all work
- **Fallback handling** — unknown input gets a helpful default message
- **Built-in help** — type `help` to list all supported commands
- **Two interfaces**
  - **Streamlit web UI** — chat-style app with sidebar quick commands
  - **CLI mode** — run `code_1.py` directly in the terminal
- **60+ commands** — greetings, AI concepts, jokes, and more

## How It Works

LogicBot follows the **IPO model**:

```
Input → Process → Output
```

1. User sends a message
2. Input is normalized (trimmed and lowercased)
3. A dictionary lookup returns the matching response
4. If no match is found, a fallback message is returned

```python
normalized = user_input.strip().lower()
if normalized in responses:
    return responses[normalized]
return "I don't understand that command. Try 'help' for options."
```

This is a **white-box** system: you can read the code and see exactly how every response is produced.

## Project Structure

```
RuleBaseChatBot/
├── app.py           # Streamlit web interface
├── code_1.py        # Core logic, response dictionary, and CLI chatbot
├── run.py           # Launcher script (uses absolute path to app.py)
├── requirements.txt # Python dependencies
└── README.md
```

## Requirements

- Python 3.10+
- [Streamlit](https://streamlit.io/) 1.28+

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/connect2waqas/RuleBaseChatBot.git
   cd RuleBaseChatBot
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Web UI (Streamlit)

From the project folder, run either:

```bash
python -m streamlit run app.py
```

or:

```bash
python run.py
```

Open the URL shown in your terminal (usually `http://localhost:8501`).

Use the sidebar for quick commands, browse all supported inputs, or type freely in the chat box.

### CLI Mode

Run the chatbot in your terminal:

```bash
python code_1.py
```

Type `exit`, `bye`, `goodbye`, `quit`, or `farewell` to end the session.

## Example Commands

| Command | Response |
|---------|----------|
| `hello` | Welcome message |
| `what is ai` | Explains artificial intelligence |
| `what is rule based ai` | Explains rule-based systems |
| `what is the ipo model` | Input → Process → Output |
| `tell me a joke` | A rule-based bot joke |
| `help` | Lists all available commands |
| `bye` | Ends the conversation |

## Concepts Covered

- Rule-based AI vs. generative AI
- Deterministic logic and guardrails
- Hash maps / dictionaries for O(1) lookup
- Control flow (if-else, loops)
- The IPO (Input–Process–Output) model
- White-box vs. black-box systems

## Author

**Connect2waqas** — [GitHub](https://github.com/connect2waqas)

## License

This project is open source. Feel free to use and modify it for learning purposes.

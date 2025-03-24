# AI Translator

EN | [中文](README_zh.md)

**AI Translator** is a multi-functional translation tool powered by both OpenAI GPT and DeepL APIs. It supports both graphical user interface (GUI) and command-line interface (CLI), making it suitable for various usage scenarios with high-quality translations.

![screenshot](docs/screenshot.png)

## ✨ Features

- **GPT Translation**: Utilizes OpenAI's GPT models for intelligent natural language translation.
- **DeepL Translation**: Integrates DeepL API for accurate and reliable results.
- **Automatic Language Detection**: Automatically detects the source language if not specified.
- **GUI Mode**: Provides a user-friendly desktop application interface.
- **Command-Line Mode**: Terminal-based mode ideal for scripting and advanced users.

## 🛠️ Requirements

- Python 3.8 or higher
- Required dependencies:
  - `openai`
  - `translate`
  - `pywebview`
  - `argparse`
  - `langdetect`
  - `python-dotenv`

It's recommended to use a virtual environment.

## 📦 Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/jz0ojiang/ai-translator.git
   cd ai-translator
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file and set your API credentials (or use CLI flags):

   ```env
   OPENAI_API_KEY=your-openai-key
   OPENAI_API_BASE=https://api.openai.com/v1
   ```

## 🚀 Usage

### GUI Mode

Launch the desktop app:

```bash
python app.py
```

### Command-Line Mode

Start the CLI mode:

```bash
python app.py --nogui
```

You'll be prompted to input text and the target language interactively.

### Command-Line Options

| Argument      | Description                                      |
|---------------|--------------------------------------------------|
| `--key`       | Specify the OpenAI API key (or via `.env`)        |
| `--gptaddr`   | Specify the base URL of the GPT API               |
| `--native`    | Use native window controls                        |
| `--debug`     | Enable debug mode                                |
| `--nogui`     | Run the app in CLI mode without GUI              |

## 📄 License

This project is released under the [MIT License](LICENSE). Free to use, modify, and distribute.

> ⚠️ This project does not include any API key. Please configure your own environment variables or `.env` file before using.

---

Feel free to open an issue if you have suggestions or encounter any problems!


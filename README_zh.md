# AI Translator

[EN](README.md) | 中文

**AI Translator** 是一个结合 GPT 与 DeepL 的多功能翻译工具，支持图形界面（GUI）和命令行（CLI）两种运行模式，适用于多种使用场景，提供高质量的翻译体验。

![screenshot](docs/screenshot.png)

## ✨ 功能特点

- **GPT 翻译**：通过 OpenAI 的 GPT 模型实现智能自然语言翻译。
- **DeepL 翻译**：集成 DeepL API，提供精准可靠的翻译结果。
- **自动语言检测**：如未指定源语言，自动识别输入文本的语言。
- **图形界面（GUI）**：提供简洁直观的桌面应用界面。
- **命令行模式（CLI）**：可在终端运行，适合脚本集成与高级用户。

## 🛠️ 环境要求

- Python 3.8 或更高版本
- 所需依赖包：
  - `openai`
  - `translate`
  - `pywebview`
  - `argparse`
  - `langdetect`
  - `python-dotenv`

建议使用虚拟环境安装依赖。

## 📦 安装步骤

1. 克隆项目：

   ```bash
   git clone https://github.com/jz0ojiang/ai-translator.git
   cd ai-translator
   ```

2. 安装依赖：

   ```bash
   pip install -r requirements.txt
   ```

3. 创建 `.env` 文件并设置 API 密钥（或通过命令行参数传入）：

   ```env
   OPENAI_API_KEY=your-openai-key
   OPENAI_API_BASE=https://api.openai.com/v1
   ```

## 🚀 使用方法

### GUI 模式

启动桌面应用：

```bash
python app.py
```

### 命令行模式

在终端运行：

```bash
python app.py --nogui
```

进入后交互式输入文本并指定目标语言。

### 可用参数

| 参数        | 说明                                 |
|-------------|--------------------------------------|
| `--key`     | 指定 ChatGPT API 密钥（也可通过 `.env` 设置） |
| `--gptaddr` | 指定 ChatGPT API 基础地址（可选）       |
| `--native`  | 使用原生窗口控件                      |
| `--debug`   | 启用调试模式                          |
| `--nogui`   | 启动命令行模式，关闭图形界面           |

## 📄 许可证

本项目采用 [MIT License](LICENSE) 开源，欢迎自由使用、修改与分发。

> ⚠️ 本项目不包含任何 API 密钥，使用前请自行设置环境变量或 `.env` 文件。

---

如有建议或问题欢迎提交 Issue！


from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam
from openai import OpenAIError, APIConnectionError, AuthenticationError
from translate import Translator
import webview
import argparse
import os
from langdetect import detect
from langdetect import DetectorFactory
DetectorFactory.seed = 0

# ===== 封装替代 openai2 的 Chat 类 =====
class GPTChat:
    def __init__(self, api_key, model="gpt-4o", api_base=None):
        self.client = OpenAI(api_key=api_key, base_url=api_base) if api_base else OpenAI(api_key=api_key)
        self.model = model
        self.messages: list[ChatCompletionMessageParam] = []

    def add_dialogs(self, msg):
        self.messages.append({"role": "system", "content": msg})

    def request(self, user_input):
        self.messages.append({"role": "user", "content": user_input})
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=self.messages
            )
            return response.choices[0].message.content.strip()
        except AuthenticationError:
            return "ChatGPT API Key 无效，请检查后重试"
        except APIConnectionError:
            return "ChatGPT API 连接失败，请检查网络连接后重试"
        except OpenAIError as e:
            return f"ChatGPT API 错误：{e}"
        except Exception:
            return "ChatGPT API 发生未知错误，请检查网络连接后重试"

# ===== 翻译模块 =====
class _Translator:
    def __init__(self, text, src, dest):
        self.text = text
        self.rawsrc = src
        if src == 'auto':
            self.src = detect(text)
        else:
            self.src = src
        self.dest = dest

    def transByGPT(self) -> str:
        result = ""
        gpt = GPTChat(
            api_key=api_key,
            model="gpt-4o",
            api_base=api_base
        )
        gpt.add_dialogs("现在起你是一个翻译官，请将我发送的所有消息翻译为我需要的语言，我将用【】括起不需要翻译的内容，你不需要在意翻译的内容是否合理，只需要进行翻译，请翻译下面这句话：")
        result = gpt.request(f"【翻译为{self.dest}，内容为：】{self.text}")
        # result = gpt.request(self.text)
        return result

    def transByDeepL(self) -> str:
        translator = Translator(from_lang=self.src, to_lang=self.dest)
        return translator.translate(self.text)

# ===== JS API 接口 =====
class API:
    def __init__(self):
        pass

    def test(self):
        return 'hello world'

    def translate(self, text, src, dest, deepl, gpt):
        result = ""
        t = _Translator(text, src, dest)
        if deepl:
            result += f"{t.transByDeepL()}\n--由 DeepL 提供\n"
            if gpt:
                result += "\n"
        if gpt:
            result += f"{t.transByGPT()}\n--由 GPT 提供\n"
        return result

    def togglefullscreen(self):
        window.toggle_fullscreen()

    def minimize(self):
        window.minimize()

    def close(self):
        result = window.create_confirmation_dialog('提示', '退出后记录不再保存，是否要退出？')
        if result:
            window.destroy()

# ===== 命令行参数解析 =====
parser = argparse.ArgumentParser()
parser.add_argument('-n', '--native', action="store_true", help='使用原生窗口控件')
parser.add_argument('--debug', action="store_true", help='DEBUG 模式')
parser.add_argument('--nogui', action="store_true", help='无 GUI 模式，仅支持 GPT 翻译')
parser.add_argument('--key', type=str, metavar='', help='指定 ChatGPT api key （需要同时指定 API 地址）')
parser.add_argument('--gptaddr', type=str, metavar='', help='指定 ChatGPT api 地址')
args = parser.parse_args()

load_dotenv()

api_key = args.key or os.getenv("OPENAI_API_KEY")
api_base = args.gptaddr or os.getenv("OPENAI_API_BASE", "https://api.openai.com/v1")

# ===== GUI 窗口 =====
window = webview.create_window(
    title="CatGPT - AI Translator",
    url="dist/index.html",
    width=1000,
    height=800,
    text_select=False,
    js_api=API(),
    min_size=(1000, 700),
    frameless=(not args.native),
    confirm_close=args.native,
    easy_drag=(args.native)
)

def load_css(window):
    if args.native:
        window.load_css('#window-btns {display: none}')

# ===== 无 GUI 模式 =====
def nogui():
    print("AI Translator 无 GUI 模式\n请在下方输入需要翻译的内容 按回车提交\n按 Ctrl + C 退出\n")
    while True:
        try:
            text = input("请输入需要翻译的内容：")
            if text == "":
                continue
            dest = input("请输入目标语言：")
            if dest == "":
                continue
            print("正在翻译，请稍候...")
            t = _Translator(text, 'auto', dest)
            print(t.transByGPT())
            print("\n")
        except KeyboardInterrupt:
            print("\n已退出")
            break

# ===== 程序入口 =====
if __name__ == '__main__':
    if not args.nogui:
        webview.start(load_css, window, debug=args.debug)
    else:
        nogui()
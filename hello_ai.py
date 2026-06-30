import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

API_KEY = os.getenv("DEEPSEEK_API_KEY")
BASE_URL = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-v4-flash")

if not API_KEY:
    print("错误：请在 .env 中设置 DEEPSEEK_API_KEY", file=sys.stderr)
    sys.exit(1)

# 第1步：配置 API 客户端
client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL,
)

# 对话历史，每次调用后追加 user / assistant 消息
messages: list[dict[str, str]] = []


def chat(user_input: str) -> str:
    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.7,
    )

    assistant_reply = response.choices[0].message.content or ""
    messages.append({"role": "assistant", "content": assistant_reply})
    return assistant_reply


def main() -> None:
    print("多轮对话已开启，输入 quit 退出\n")
    while True:
        user_input = input("你: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit", "q"):
            break
        reply = chat(user_input)
        print(f"AI: {reply}\n")


if __name__ == "__main__":
    main()

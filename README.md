# Hello AI

基于 DeepSeek API 的命令行多轮对话示例，使用 OpenAI 兼容 SDK 调用模型，并自动维护对话历史。

## 功能

- 多轮对话：每次请求携带完整 `messages` 历史
- 环境变量管理 API Key，密钥不写入代码
- 支持 DeepSeek OpenAI 兼容接口

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境变量

```bash
cp .env.example .env
```

编辑 `.env`，填入你的 DeepSeek API Key：

```env
DEEPSEEK_API_KEY=sk-your-api-key-here
DEEPSEEK_BASE_URL=https://api.deepseek.com
DEEPSEEK_MODEL=deepseek-v4-flash
```

### 3. 运行

```bash
python3 hello_ai.py
```

输入消息与 AI 对话，输入 `quit`、`exit` 或 `q` 退出。

## 项目结构

```
hello-ai-project/
├── hello_ai.py       # 主程序
├── .env.example      # 环境变量模板
├── .gitignore        # 忽略 .env 和虚拟环境
├── requirements.txt  # Python 依赖
└── README.md         # 项目说明
```

## 环境变量

| 变量名 | 必填 | 说明 |
|--------|------|------|
| `DEEPSEEK_API_KEY` | 是 | DeepSeek API 密钥 |
| `DEEPSEEK_BASE_URL` | 否 | API 地址，默认 `https://api.deepseek.com` |
| `DEEPSEEK_MODEL` | 否 | 模型名称，默认 `deepseek-v4-flash` |

## 注意事项

- 请勿将 `.env` 提交到 Git，其中包含敏感密钥
- 确保 DeepSeek 账户有足够余额

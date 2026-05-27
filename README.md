# ATDTS Web UI

企业级 AI 助手界面，基于 Hermes Web UI 修改。

## 功能特点

- 🌐 浏览器访问的 Web UI（支持暗色/亮色主题）
- 💬 对话管理、任务计划、看板、技能管理
- 🧠 记忆管理、多会话支持
- 📁 工作区文件浏览
- 📊 使用分析面板
- 🎤 语音输入模式

## 安装

### 环境要求

- Python 3.10+
- pyyaml

### 步骤

```bash
# 克隆仓库
git clone https://github.com/atdts/atdts-webui.git
cd atdts-webui

# 安装依赖
pip install pyyaml

# 启动服务
python server.py
```

然后浏览器打开 http://127.0.0.1:8787/

## 配置 Agent

ATDTS Web UI 需要搭配 Hermes Agent 后端使用。确保 agent 在以下路径之一：

- `~/.hermes/hermes-agent/`
- `../hermes-agent/`（与本仓库同级的目录）
- 或者通过环境变量指定：

```bash
export HERMES_WEBUI_AGENT_DIR=/path/to/hermes-agent
python server.py
```

## 环境变量

| 变量 | 默认值 | 说明 |
|------|--------|------|
| `HERMES_WEBUI_HOST` | `127.0.0.1` | 监听地址 |
| `HERMES_WEBUI_PORT` | `8787` | 监听端口 |
| `HERMES_WEBUI_AGENT_DIR` | 自动探测 | Agent 目录路径 |
| `HERMES_WEBUI_DEFAULT_WORKSPACE` | `~/workspace` | 默认工作区 |

## 部署

### Docker

```bash
docker run -d \
  -p 8787:8787 \
  -v /path/to/hermes-agent:/root/.hermes/hermes-agent \
  atdts/atdts-webui
```

### systemd（Linux）

```ini
[Unit]
Description=ATDTS Web UI
After=network.target

[Service]
Type=simple
User=你的用户名
WorkingDirectory=/path/to/atdts-webui
ExecStart=/usr/bin/python3 server.py
Environment="HERMES_WEBUI_HOST=0.0.0.0"
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

## 许可证

MIT License
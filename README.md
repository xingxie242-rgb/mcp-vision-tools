# MCP Vision Tools

一个基于 [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) 的视觉工具服务：把图片处理能力封装成 Agent 可通过 Function Calling / MCP 工具调用的外部工具，为不具备图像输入能力的主模型补齐多模态能力缺口，无需更换主模型。

> 说明：本仓库是我早期 MCP 视觉工具项目核心链路的重新实现（原代码已遗失），聚焦可运行、可测试的最小版本；工具契约与设计思路与原项目一致。

## 设计思路

- **工具契约固定**：图片路径输入 → 结构化字典输出，字段约定明确，Agent 无需解析自由文本。
- **核心逻辑与协议层分离**：`vision_tools.py` 是纯函数实现，可独立单测；`server.py` 只负责 MCP 工具注册与传输。
- **可复用**：任意图像处理任务都可复用同一组工具，主模型无需改造即可调用。

## 工具列表

| 工具 | 输入 | 输出 |
|---|---|---|
| `get_image_info` | 图片路径 | 格式、模式、宽高、文件大小 |
| `resize_image` | 路径、宽、高、输出路径 | 输出路径与尺寸 |
| `convert_format` | 路径、输出路径（按扩展名转换） | 输出路径与格式 |
| `edge_detect` | 路径、输出路径 | 边缘检测结果图路径 |
| `dominant_colors` | 路径、top_n | 主要颜色（十六进制）及频次 |

## 快速开始

```bash
pip install -r requirements.txt
python server.py          # 以 stdio 方式启动 MCP 服务
```

在支持 MCP 的客户端（如 Claude Code）中注册：

```json
{
  "mcpServers": {
    "vision-tools": {
      "command": "python",
      "args": ["/path/to/mcp-vision-tools/server.py"]
    }
  }
}
```

也可以不经 MCP 直接调用核心函数：

```python
import vision_tools
print(vision_tools.get_image_info("photo.png"))
print(vision_tools.dominant_colors("photo.png", top_n=3))
```

## 运行测试

```bash
pip install pytest
pytest tests/ -v
```

## 项目结构

```
mcp-vision-tools/
├── server.py          # MCP 服务入口（工具注册）
├── vision_tools.py    # 核心图片处理函数
├── tests/             # 单元测试
├── examples/          # 调用示例
└── requirements.txt
```

## 后续计划

- 接入视觉大模型 API，增加图像描述 / OCR 工具
- 增加批量处理与异步任务支持
- 补充调用链路的效果评测记录

## 技术栈

Python · MCP 协议 · Pillow · Function Calling / 工具调用 · 结构化输出

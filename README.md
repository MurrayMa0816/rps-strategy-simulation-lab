# 重复博弈中的策略仿真实验

[English instructions](README.en.md)

这是本科工科仿真实验的配套工程。以重复石头剪刀布说明，怎样通过对照检验策略优势从哪里来，怎样把仿真记录写成有边界的结论，以及怎样把 AI 反馈用在这两个过程中。

## 实验问题

按“石头、布、剪刀”的周期预测对手，为什么有时每轮都赢？课堂把两种策略和两种对手方式交叉比较。策略是始终出石头和按既定周期预测并反制；对手按原周期出招，或将同一份出招列表打乱。两种对手都出 20 次石头、20 次布和 20 次剪刀。固定出石头的策略在两种对手下都是零分基线。反制策略只知道轮次和预设周期，实际对手出招由仿真器单独处理。

| 对手出招 | 固定出石头 | 按原周期预测并反制 |
| --- | ---: | ---: |
| 固定周期 | 0 | 1.0000 |
| 等频打乱 | 0 | 0.0283 |

胜、平、负分别计 1、0、−1 分。每局 60 轮，打乱条件使用种子 0–29。表中每格为 1,800 轮的平均得分。固定周期是确定性基准，重复计算不会产生新的独立样本。0.0283 是在这 30 个打乱安排上得到的均值。在每种出招各 20 次且均匀打乱的设定下，此固定反制策略单轮的理论期望得分是 0。

## 快速复算

需要 Python 3.11。以下命令同时适用于 PowerShell 和常见 Linux/macOS shell。实验仿真使用 Python 标准库。

```text
python -m unittest -v
python lab.py simulate --output results/main
python lab.py transfer --output results/transfer
```

每个输出目录含 `runs.csv` 和 `summary.json`。CSV 包含对手安排、种子、策略、轮次、对手动作、策略动作和当轮得分。用新目录运行可以同时保留两次结果。教师可在学生提交预测后发放主实验输出，在个人作答提交后发放迁移任务的复算结果。

## AI 怎么用

运行示例使用 `examples/` 中编写的学生初答。实际教学中，学生先保存自己的初答，然后按阶段生成完整模型输入。下面是课前命令，课中和课后分别将两个 `before` 替换为 `during` 和 `after`。

```text
python lab.py feedback before --answer examples/before.txt --output session/before
```

命令保存完整的 `messages.json`。在支持对话的界面中提交这组消息，并保存模型名称、运行日期、实际输出与可见设置。可以使用本地 llama.cpp 直接执行并自动保存原始记录。示例使用官方的 Qwen2.5-1.5B-Instruct-GGUF，Q4_K_M，模型仓库修订号 `91cad51170dc346986eccefdc2dd33a9da36ead9`。下载指定文件后，以 CPU 模式启动服务。

```text
llama-server -m qwen2.5-1.5b-instruct-q4_k_m.gguf --alias qwen2.5-1.5b-instruct-q4_k_m --host 127.0.0.1 --port 8085 -c 4096 -ngl 0 -t 4 -np 1
python lab.py feedback before --answer examples/before.txt --output local_trial/before --model qwen2.5-1.5b-instruct-q4_k_m
```

通过 `--model` 运行时，程序请求本机服务，保存完整请求、原始响应、可读反馈和服务返回的模型标识。每个阶段从一组新消息开始，温度为 0，最大生成 160 个 token，种子为 20261226。默认使用带明确核查字段和回答格式的提示词，`--protocol initial` 重现第一版提示词。模型输出由教师或学生对照来源检查。仿真和评分可独立运行，AI 生成文本可能随运行环境改变。

- [学生任务、教师评分与反馈验收](docs/teaching_protocol.md)
- [模型试跑与人工核查](reproduction/model_review.md)
- [Qwen 官方模型文件](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/tree/91cad51170dc346986eccefdc2dd33a9da36ead9)
- [llama.cpp 运行环境](https://github.com/ggml-org/llama.cpp)

工程的原创代码和文档使用 [MIT 许可证](LICENSE)。模型权重及运行环境通过各自项目获取。

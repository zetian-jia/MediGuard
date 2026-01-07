# MediGuard (病历文书质控卫士)

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Alpha-orange.svg)]()

> **Slogan:** 🛡️💰守护你的绩效，从拦截每一个低级笔误开始。在医保拒付与医疗纠纷面前，先把自己“救”了。

## 🚑 痛点与解决方案

作为一线临床医生，写病历时最怕遇到以下“至暗时刻”：

* **左右不分（侧别错误）：** 诊断是“左侧”，查体写“右侧”，手术记录又写“左侧”。（神经外科/骨科/眼科大忌）
* **“时间穿越”：** 入院时间晚于出院时间，或者现病史时间线混乱。
* **逻辑断层：** 诊断写了“低钾血症”，但病程记录里全无补钾描述；或者有高血压病史，体格检查血压却从未测量。
* **数值异常：** 血压写成 1200/80 mmHg，体温 370℃。
* **网络隔离：** 医院内网电脑常常没网，云端 AI 工具根本用不了。

**MediGuard** 专为解决上述问题而生。它是一个**离线优先**的病历质控工具，相当于给你的病历做一次“体检”。

## 🚀 极速上手 (医生版使用指南)

### 1. 准备工作

确保你的电脑安装了 Python 环境。
下载本项目后，在文件夹内打开终端（Terminal/CMD），运行安装依赖命令：

```bash
pip install -r requirements.txt
```

### 2. 开始“体检”

假设你已经把病历文本复制到了一个 txt 文件中（例如项目自带的 `dummy_input.txt`）。

在终端运行以下命令，即可生成一份**“避坑指南”**：

```bash
# 检查单个病历文件 (使用默认通用规则)
python main.py check dummy_input.txt

# 检查单个病历文件 (指定神经外科规则)
# 假设你有一个 data 文件夹存放病历
python main.py check ./data/张三_出院小结.txt --rules neurosurgery

# 批量检查整个文件夹下的所有 txt 文件
python main.py check ./data/2026_01_批次/
```

> **提示：** 如果你想开启 AI 语义深度检查（需要本地已配置 Local LLM 环境），可以加上 `--llm` 参数：
> `python main.py check dummy_input.txt --llm`

### 3. 查看报告

检查结果会**直接显示在屏幕上**。你将看到：

* 🔴 **[ERROR] 致命错误**：左右侧别不一致、性别器官冲突（如男性子宫）、时间逻辑倒错。
* 🟡 **[WARNING] 警告**：DRG 关键入组词汇缺失（如：缺“显微镜下”）、数值可疑。
* 🔵 **[INFO] 提示**：建议补充的描述。

---

## 🏗 技术架构 (安全、离线)

MediGuard 采用混合架构，确保在**完全断网**的医院电脑上也能拦截 90% 的硬伤。您的病人数据**不会**上传到任何云端。

```mermaid
graph TD
    A["输入: 病历文本 (.txt)"] --> B("预处理与清洗")
    B --> C{"MediGuard 核心引擎"}
    
    subgraph "🔴 离线硬逻辑层 (无需联网)"
    C --> D["正则匹配器"]
    C --> E["逻辑校验器"]
    C --> F["时间线分析"]
    end
    
    subgraph "🧠 本地增强层 (可选)"
    C --> G["本地大模型 (Local LLM)"]
    end
    
    D --> I["输出: 质控报告"]
    E --> I
    F --> I
    G --> I
```

* **Layer 1: 离线硬逻辑 (Rule-Based)**
    * 毫秒级校验。
    * 拦截：性别/侧别错误、时间逻辑、必填关键词、数值范围。
    * **特点：快，准，无需显卡，无需外网。**

* **Layer 2: 本地 AI (Local LLM - Optional)**
    * 如果电脑配置允许，可连接本地运行的 DeepSeek/Qwen/Llama。
    * 拦截：语义矛盾（如“神志清楚”与“呼之不应”同时出现）。

---

## 📂 规则配置 (科室个性化)

你需要关注 `assets` 和 `rules` 目录，这里定义了你的“科室潜规则”。

```text
MediGuard/
├── assets/                 # 🏥 基础词库
│   ├── keywords_ns.json    # 专科高价值词汇
│   ├── conflicts_sex.json  # 性别互斥词库
│   └── drug_pairs.json     # 诊断-药物逻辑
├── rules/                  # 📝 规则配置文件 (在这里自定义)
│   ├── general.yaml        # 通用规则 (适用于全院)
│   └── neurosurgery.yaml   # 神经外科专用规则
└── main.py                 # 启动程序
```

### 🛠 如何添加自己的规则？

比如你是心内科医生，想加一条：**“诊断‘心肌梗死’必须描述‘肌钙蛋白’结果”**。

只需新建或编辑 `rules/cardiology.yaml`：

```yaml
required_keywords:
  - condition: "心肌梗死"
    must_contain: ["肌钙蛋白", "CK-MB"]
    missing_msg: "警告：诊断心梗未提及心肌酶谱，可能导致病案首页质控扣分！"
```

然后在运行时指定规则：`python main.py check ... --rules cardiology`

---

## ⚠️ 免责声明 (Disclaimer)

本工具旨在辅助医务人员发现文书中的逻辑错误和笔误，**不能**替代医生的最终审核与临床判断。请勿在未脱敏的情况下将患者数据上传至任何公共网络或第三方云服务。
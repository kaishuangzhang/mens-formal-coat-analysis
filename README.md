# mens-formal-coat-analysis 零售销售数据分析

## 项目背景
针对某男式正装大衣零售品牌的历史交易数据，通过 Python 进行端到端的数据清洗、分析与可视化，分析销售趋势、尺码需求分布及热销款式，为库存管理与采购决策提供数据支撑。

## 数据来源
- Kaggle 数据集：[Mens Formal Coat Sales & Inventory](https://www.kaggle.com/datasets/tayyab1805/mens-formal-coat-store-sales-and-purchases-dataset)
- 数据规模：包含 4 张核心表——销售记录（sales）、采购订单（purchases）、外套属性（coat-articles）、布料属性（cloth-attributes）
- 数据特点：含日期、尺码字典（JSON格式）、款式、面料等多维度字段，存在缺失值、重复记录及测试数据（Sample）

## 工具与技术栈
- 语言：Python 3
- 核心库：pandas（数据清洗）、matplotlib / seaborn（数据可视化）
- 开发环境：VS Code

## 处理流程

### 1. 数据格式转换
将原始 `.xls` 文件批量转换为 `.csv` 格式，统一数据入口。

### 2. 数据清洗 (`scripts/python/clean_data.py`)
- 过滤测试数据（如 article 为 'Sample' 的行）
- 去除关键字段缺失的行与完全重复记录
- 解析 'sizes' 列中的 JSON 字典字符串，展开为独立尺码列（32-46）
- 统一日期格式，标准化列名

### 3. 业务分析 (`scripts/python/analyze_data.py`)
- 月度销售趋势：按月份统计总销量，识别销售旺季
- 尺码需求分布：统计各尺码总销量，指导库存配比
- 热销款式 TOP 5：关联外套属性表，识别最受欢迎款式

### 4. 可视化输出
生成 3 张业务图表，保存至 `visuals/` 目录。

## 关键发现

| 分析维度 | 核心发现 |
|---------|---------|
| 销售旺季 | 10 月为销售高峰（需提前备货） |
| 最热门尺码 | 36 及 38 码需求最大（分别占总销量 21.9%、21.5%） |
| 销量冠军款式 | 款式 3167（共售出 185 件） |

>  具体数值请运行脚本后在终端查看，或参考 `visuals/` 中的图表。

##  项目结构
```text

mens-formal-coat-analysis/

├── data/                   # 数据目录

│   ├── raw/                # 原始数据（未处理）

│   │   ├── cloth-attributes_true.csv

│   │   ├── coat-articles_true.csv

│   │   ├── purchases_true.csv

│   │   └── sales_true.csv

│   ├── processed/          # 处理后的干净数据

│   │   ├── cloth_attrs_clean.csv

│   │   ├── coat_articles_clean.csv

│   │   ├── purchase_clean.csv

│   │   └── sales_clean.csv

│   ├── analyze.py          # 数据分析主脚本

│   ├── clean_date.py       # 日期清洗脚本

│   └── convert.py          # 数据转换脚本

├── visuals/                # 可视化图表输出目录

│   ├── monthly_sales_trend.png

│   ├── size_distribution.png

│   ├── top5_styles.png

│   └── top5_styles_RIGHT.png

├── .gitignore              # Git 忽略配置文件

├── LICENSE                 # 开源许可证

├── README.md               # 项目说明文档

└── requirements.txt        # Python 依赖库清单

```

##安装与运行

###1.克隆仓库
git clone https://github.com/kaishuangzhang/mens-formal-coat-analysis.git
cd mens-formal-coat-analysis

###2.安装依赖
确保已安装 Python 3.8+，然后安装所需库：
pip install -r requirements.txt

> 核心依赖：`pandas`、`numpy`、`matplotlib`、`seaborn`、`openpyxl`、`xlrd`

###3.运行脚本
按顺序执行以下三个步骤，完成从原始数据到可视化图表的完整流程：

**Step 1：数据格式转换（.xls → .csv）**
python convert.py
将 `data/raw/` 目录下的 `.xls` 文件批量转换为 `.csv` 格式。

**Step 2：数据清洗**
python clean_date.py
读取原始 CSV，处理缺失值、重复记录、解析尺码字典字段，输出干净数据到 `data/processed/`。

**Step 3：业务分析与可视化**
python analyze.py
执行分析逻辑，生成 3 张业务图表，自动保存到 `visuals/` 目录：
- `monthly_sales_trend.png` — 月度销售趋势
- `size_distribution.png` — 尺码销量分布
- `top5_styles_RIGHT.png` — 销量 TOP 5 外套款式

###4.查看结果
打开 `visuals/` 文件夹即可查看所有生成的图表。终端也会同步输出关键业务发现（如最旺月份、最热门尺码等）。
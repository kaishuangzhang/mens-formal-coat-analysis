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
将原始 '.xls' 文件批量转换为 '.csv' 格式，统一数据入口。

### 2. 数据清洗 ('scripts/python/clean_data.py')
- 过滤测试数据（如 article 为 'Sample' 的行）
- 去除关键字段缺失的行与完全重复记录
- 解析 'sizes' 列中的 JSON 字典字符串，展开为独立尺码列（32-46）
- 统一日期格式，标准化列名

### 3. 业务分析 ('scripts/python/analyze_data.py')
- 月度销售趋势：按月份统计总销量，识别销售旺季
- 尺码需求分布：统计各尺码总销量，指导库存配比
- 热销款式 TOP 5：关联外套属性表，识别最受欢迎款式

### 4. 可视化输出
生成 3 张业务图表，保存至 'visuals/' 目录。

## 关键发现

| 分析维度 | 核心发现 |
|---------|---------|
| 销售旺季 | 10 月为销售高峰（需提前备货） |
| 最热门尺码 | 36 及 38 码需求最大（分别占总销量 21.9%、21.5%） |
| 销量冠军款式 | 款式 3167（共售出 185 件） |

>  具体数值请运行脚本后在终端查看，或参考 'visuals/' 中的图表。

##  项目结构

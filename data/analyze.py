"""
Mens Formal Coat - 业务分析与可视化脚本
功能：读取 processed 目录下的干净数据，进行业务分析并生成可视化图表
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from datetime import datetime

# 设置中文字体（防止 Windows 下中文乱码）
plt.rcParams['font.sans-serif'] = ['SimHei']  # 黑体
plt.rcParams['axes.unicode_minus'] = False

# ============ 1. 配置路径 ============
PROCESSED_DIR = r"F:\mens_formal_coat\mens-formal-coat-analysis-main\data\processed"
VISUALS_DIR = r"F:\mens_formal_coat\mens-formal-coat-analysis-main\visuals"

# 确保图表输出目录存在
os.makedirs(VISUALS_DIR, exist_ok=True)

# ============ 2. 读取清洗后的数据 ============
print("读取清洗后的数据...")
sales_df = pd.read_csv(f"{PROCESSED_DIR}/sales_clean.csv")
coats_df = pd.read_csv(f"{PROCESSED_DIR}/coat_articles_clean.csv")

print(f"销售数据: {sales_df.shape[0]} 行")
print(f"外套属性数据: {coats_df.shape[0]} 行")

# ============ 3. 数据预处理 ============
# 将日期列转换为 datetime 格式（如果还没转的话）
sales_df['date'] = pd.to_datetime(sales_df['date'], errors='coerce')
# 提取月份
sales_df['month'] = sales_df['date'].dt.month

# 尺码列名列表（根据之前清洗时展开的列）
size_columns = ['32', '34', '36', '38', '40', '42', '44', '46']

# ============ 分析一：月度销售趋势 ============
print("分析一：月度销售趋势...")
# 按月份统计订单数（每行为一个订单）
monthly_orders = sales_df.groupby('month').size().reset_index(name='order_count')
# 按月份统计总销量（所有尺码加总）
monthly_quantity = sales_df[size_columns].sum(axis=1)
sales_df['total_quantity'] = monthly_quantity
monthly_sales = sales_df.groupby('month')['total_quantity'].sum().reset_index()

plt.figure(figsize=(10, 5))
plt.plot(monthly_sales['month'], monthly_sales['total_quantity'], marker='o', linewidth=2, color='#2E86AB')
plt.title('月度销售总量趋势', fontsize=14)
plt.xlabel('月份')
plt.ylabel('销售总件数')
plt.xticks(range(1, 13))
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(f"{VISUALS_DIR}/monthly_sales_trend.png", dpi=150)
plt.close()
print("✅ 图表已保存: monthly_sales_trend.png")

# ============ 分析二：尺码销量分布 ============
print("分析二：尺码销量分布...")
# 计算每个尺码的销量
size_totals = {}
for size in size_columns:
    if size in sales_df.columns:
        size_totals[size] = sales_df[size].sum()

size_df = pd.DataFrame(list(size_totals.items()), columns=['尺码', '销量'])
size_df = size_df.sort_values('尺码')

#计算所有尺码销售总和，记为总销量
total_sales=size_df['销量'].sum()

plt.figure(figsize=(10, 5))
bars = plt.bar(size_df['尺码'].astype(str), size_df['销量'], color='#A23B72')
plt.title('各尺码销量分布', fontsize=14)
plt.xlabel('尺码')
plt.ylabel('销量')

# 在柱子上标注数值
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height + 0.05,
             f'{int(height)} ({height/total_sales * 100 : .1f}%)', ha='center', va='bottom')
plt.tight_layout()
plt.savefig(f"{VISUALS_DIR}/size_distribution.png", dpi=150)
plt.close()
print("✅ 图表已保存: size_distribution.png")

# ============ 分析三：外套款式销量 TOP 5 ============
# # ============ 分析三：外套款式销量 TOP 5 ============
# print("分析三：外套款式销量 TOP 5...")

# # 【关键修复】统一 article 列的数据类型为字符串，避免合并报错
# sales_df['article'] = sales_df['article'].astype(str).str.strip()
# coats_df['article'] = coats_df['article'].astype(str).str.strip()

# # 将销售数据与外套属性表合并
# merged_df = sales_df.merge(coats_df, on='article', how='left')

# # 计算每个款式的总销量（尺码加总）
# group_col = 'article' 
# style_sales = merged_df.groupby(group_col)[size_columns].sum().sum(axis=1).reset_index(name='total_sales')
# style_sales = style_sales.sort_values('total_sales', ascending=False).head(5)

# style_sales['label'] = style_sales['article'].astype(str) + '  (销量: ' + style_sales['total_sales'].astype(int).astype(str) + ')'

# plt.figure(figsize=(10, 5))
# plt.barh(style_sales[group_col].astype(str), style_sales['total_sales'], color='#F18F01')
# plt.title('销量 TOP 5 外套款式', fontsize=14)
# plt.xlabel('销量')
# plt.ylabel('款式')

# #柱状图上显示具体销量
# #plt.bar_label(bars,padding=5,fontsize=10,fontweight='bold',color='black')

# plt.gca().invert_yaxis()  # 倒转Y轴，让最高的在顶部
# plt.xlim(0, style_sales['total_sales'].max() * 1.1)  # 设置X轴范围，留出空间显示数值
# plt.tight_layout()
# plt.savefig(f"{VISUALS_DIR}/top5_styles.png", dpi=150)
# plt.close()
# print("✅ 图表已保存: top5_styles.png")

# ============ 分析三：外套款式销量 TOP 5 ============
# ============ 分析三：外套款式销量 TOP 5 ============
print("分析三：外套款式销量 TOP 5...")

# 统一 article 列的数据类型为字符串，避免合并报错
sales_df['article'] = sales_df['article'].astype(str).str.strip()
coats_df['article'] = coats_df['article'].astype(str).str.strip()

# 将销售数据与外套属性表合并
merged_df = sales_df.merge(coats_df, on='article', how='left')

# 计算每个款式的总销量（尺码加总）
group_col = 'article'
style_sales = merged_df.groupby(group_col)[size_columns].sum().sum(axis=1).reset_index(name='total_sales')
style_sales = style_sales.sort_values('total_sales', ascending=False).head(5)

plt.figure(figsize=(10, 5))
bars = plt.barh(style_sales['article'].astype(str), style_sales['total_sales'], color='#F18F01')
plt.title('销量 TOP 5 外套款式', fontsize=14)
plt.xlabel('销量')
plt.ylabel('款式')

# 【核心】在柱子右侧显示具体销量数值
for bar in bars:
    width = bar.get_width()
    plt.text(width + 2, bar.get_y() + bar.get_height()/2, f'{int(width)}',
             va='center', ha='left', fontweight='bold', fontsize=11, color='black')

plt.gca().invert_yaxis()  # 倒转Y轴，让最高的在顶部
plt.tight_layout()
# 用全新的文件名，确保不被缓存
plt.savefig(f"{VISUALS_DIR}/top5_styles_RIGHT.png", dpi=150)
plt.close()

print("✅ 图表已保存: top5_styles_RIGHT.png")
print("TOP 5 款式及销量：")
for _, row in style_sales.iterrows():
    print(f"  款式 {row['article']}: {int(row['total_sales'])} 件")

# ============ 4. 输出关键发现 ============
print("" + "="*50)
print("关键业务发现摘要")
print("="*50)
print(f"1. 销售最旺月份: 第 {monthly_sales.loc[monthly_sales['total_quantity'].idxmax(), 'month']} 月")
print(f"2. 最热门尺码: {size_df.loc[size_df['销量'].idxmax(), '尺码']} 码 (销量 {size_df['销量'].max()} 件)")
print(f"3. 销量冠军款式: {style_sales.iloc[0][group_col]} (共 {style_sales.iloc[0]['total_sales']} 件)")
print(f"4. 数据覆盖月份数: {sales_df['month'].nunique()} 个月")
print("="*50)
print(f"✅ 所有分析完成！图表已保存到: {VISUALS_DIR}")
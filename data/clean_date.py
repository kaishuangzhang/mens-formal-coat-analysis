"""
Mens Formal Coat - 数据清洗脚本
"""

import pandas as pd
import os

# ============ 1. 设置路径 ============
RAW_DIR = r"F:\mens_formal_coat\mens-formal-coat-analysis-main\data\raw"
PROCESSED_DIR = r"F:\mens_formal_coat\mens-formal-coat-analysis-main\data\processed"

# 确保输出目录存在
os.makedirs(PROCESSED_DIR, exist_ok=True)

# ============ 2. 定义辅助函数 ============
def clean_date(date_val):
    """简单清理日期格式"""
    if pd.isna(date_val):
        return None
    return str(date_val).strip()

def parse_sizes(size_str):
    """解析 sizes 字典字符串"""
    try:
        # 将单引号替换为双引号，防止 JSON 解析失败
        return eval(size_str.replace("'", '"'))
    except:
        return {}

# ============ 3. 读取数据并标准化列名 ============
print("开始读取原始数据...")

sales_df = pd.read_csv(f"{RAW_DIR}/sales_true.csv")
purchases_df = pd.read_csv(f"{RAW_DIR}/purchases_true.csv")
coats_df = pd.read_csv(f"{RAW_DIR}/coat-articles_true.csv")
cloth_df = pd.read_csv(f"{RAW_DIR}/cloth-attributes_true.csv")

# 【关键修复】去除列名的首尾空格，并转为小写，避免 KeyError
sales_df.columns = sales_df.columns.str.strip().str.lower()
purchases_df.columns = purchases_df.columns.str.strip().str.lower()
coats_df.columns = coats_df.columns.str.strip().str.lower()
cloth_df.columns = cloth_df.columns.str.strip().str.lower()

print(f"原始数据读取完成: 销售{sales_df.shape[0]}行, 采购{purchases_df.shape[0]}行, 外套{coats_df.shape[0]}行, 布料{cloth_df.shape[0]}行。")

# ============ 4. 清洗销售数据 (sales) ============
print("正在清洗销售数据...")
sales_df = sales_df[sales_df['article'].astype(str).str.lower() != 'sample']
sales_df = sales_df.dropna(subset=['article', 'date', 'customer'])
sales_df['date'] = sales_df['date'].apply(clean_date)

# 解析 sizes 列
sizes_expanded = sales_df['sizes'].apply(parse_sizes).apply(pd.Series)
sales_df = pd.concat([sales_df.drop('sizes', axis=1), sizes_expanded], axis=1)
sales_df = sales_df.drop_duplicates()
print(f"销售数据清洗完成，剩余 {sales_df.shape[0]} 行。")

# ============ 5. 清洗采购数据 (purchases) ============
print("正在清洗采购数据...")
purchases_df = purchases_df.dropna(subset=['article', 'date', 'purchased_by'])
purchases_df['date'] = purchases_df['date'].apply(clean_date)

# 【关键修复】使用 .get() 或 in 判断列是否存在，防止报错
if 'purchase_date' in purchases_df.columns:
    purchases_df['purchase_date'] = purchases_df['purchase_date'].apply(clean_date)
if 'reserved_on' in purchases_df.columns:
    purchases_df['reserved_on'] = purchases_df['reserved_on'].apply(clean_date)

sizes_expanded_p = purchases_df['sizes'].apply(parse_sizes).apply(pd.Series)
purchases_df = pd.concat([purchases_df.drop('sizes', axis=1), sizes_expanded_p], axis=1)
purchases_df = purchases_df.drop_duplicates()
print(f"采购数据清洗完成，剩余 {purchases_df.shape[0]} 行。")

# ============ 6. 清洗外套属性数据 (coat-articles) ============
print("正在清洗外套属性数据...")
# 注意：转小写后，列名变成了 'article'
coats_df = coats_df.dropna(subset=['article'])
coats_df = coats_df[coats_df['article'].astype(str).str.lower() != 'sample']
coats_df = coats_df.drop_duplicates(subset=['article'])
print(f"外套属性数据清洗完成，剩余 {coats_df.shape[0]} 行。")

# ============ 7. 清洗布料属性数据 (cloth-attributes) ============
print("正在清洗布料属性数据...")
# 注意：转小写后，列名变成了 'reference'
cloth_df = cloth_df.dropna(subset=['reference'])
cloth_df = cloth_df.drop_duplicates(subset=['reference'])
print(f"布料属性数据清洗完成，剩余 {cloth_df.shape[0]} 行。")

# ============ 8. 保存清洗后的数据 ============
print("正在保存清洗后的数据...")
sales_df.to_csv(f"{PROCESSED_DIR}/sales_clean.csv", index=False, encoding='utf-8-sig')
purchases_df.to_csv(f"{PROCESSED_DIR}/purchase_clean.csv", index=False, encoding='utf-8-sig')
coats_df.to_csv(f"{PROCESSED_DIR}/coat_articles_clean.csv", index=False, encoding='utf-8-sig')
cloth_df.to_csv(f"{PROCESSED_DIR}/cloth_attributes_clean.csv", index=False, encoding='utf-8-sig')

print(f"✅ 全部清洗完成！干净数据已保存到: {PROCESSED_DIR}")
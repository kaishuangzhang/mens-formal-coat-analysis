# """
# Mens Formal Coat - 数据格式转换脚本（最终修正版）
# 功能：识别真正的CSV文件，读取并重新保存为标准CSV（修复可能的编码问题）
# """

import os
import pandas as pd

# ============ 1. 配置路径 ============
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_DIR = os.path.join(CURRENT_DIR, "raw")

if not os.path.exists(RAW_DIR):
    print(f"❌ 错误：找不到 raw 文件夹 {RAW_DIR}")
    exit()

# ============ 2. 遍历并处理文件 ============
print(f"开始扫描文件夹: {RAW_DIR}...")
converted_count = 0

for filename in os.listdir(RAW_DIR):
    # 只处理名字里带 csv 的文件
    if "csv" in filename.lower():
        file_path = os.path.join(RAW_DIR, filename)
        
        # 生成纯净的输出文件名
        base_name = os.path.splitext(filename)[0]
        output_path = os.path.join(RAW_DIR, f"{base_name}_true.csv")
        
        try:
            # ============ 3. 作为真正的 CSV 读取 ============
            print(f"正在读取(真实CSV): {filename}...")
            # 尝试常见编码，如果是纯英文数字通常用 utf-8，有中文用 gbk
            try:
                df = pd.read_csv(file_path, encoding='utf-8')
            except UnicodeDecodeError:
                df = pd.read_csv(file_path, encoding='gbk')
            
            # ============ 4. 导出为标准的 CSV ============
            # index=False: 不保存行索引
            # encoding='utf-8-sig': 防止乱码，完美兼容 Windows Excel
            df.to_csv(output_path, index=False, encoding='utf-8-sig')
            
            print(f"✅ 转换成功: {filename}  -->  {base_name}_true.csv")
            converted_count += 1
            
        except Exception as e:
            print(f"❌ 转换失败: {filename}，错误信息: {e}")

# ============ 5. 完成提示 ============
print(f"批量转换完成！共成功转换 {converted_count} 个文件。")
print(f"真正的标准 CSV 文件已保存在: {RAW_DIR}")
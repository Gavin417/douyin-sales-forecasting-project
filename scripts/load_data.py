import pandas as pd
from pathlib import Path

RAW_DIR = Path("../data/raw")

files = list(RAW_DIR.glob("*.xlsx")) + list(RAW_DIR.glob("*.csv"))

# 核心字段映射（统一后的英文名）
COLUMN_MAPPING = {
    "主订单编号": "main_order_id",
    "子订单编号": "sub_order_id",
    "选购商品": "product_name",
    "商品ID": "product_id",
    "货品ID": "sku_id",
    "商家编码": "merchant_sku_code",
    "商品数量": "quantity",
    "商品金额": "product_amount",
    "订单完成时间": "completed_at",
    "订单应付金额": "payable_amount",
    "优惠总金额": "total_discount",
    "平台优惠": "platform_discount",
    "商家优惠": "merchant_discount",
    "达人优惠": "creator_discount",
    "商家改价": "merchant_price_adjustment",
    "支付优惠": "payment_discount",
    "手续费": "service_fee",
    "红包抵扣": "red_packet_deduction"
}

all_data = []

for file in files:
    print(f"\n正在处理: {file.name}")

    # 读取文件
    if file.suffix == ".xlsx":
        df = pd.read_excel(file)
    else:
        df = pd.read_csv(file, low_memory=False)

    # 只保留核心字段（如果存在）
    available_cols = [col for col in COLUMN_MAPPING.keys() if col in df.columns]
    df = df[available_cols]

    # 重命名成统一英文
    df = df.rename(columns=COLUMN_MAPPING)

    print("保留字段数:", len(df.columns))
    print(df.columns.tolist())

    all_data.append(df)

# 合并全年
full_df = pd.concat(all_data, ignore_index=True)

# =========================
# 开始正式清洗
# =========================

print("\n开始正式清洗...")

# 1. 删除重复订单（按子订单去重）
before_rows = full_df.shape[0]
full_df = full_df.drop_duplicates(subset=["sub_order_id"])
after_rows = full_df.shape[0]

print(f"删除重复订单: {before_rows - after_rows}")
print(f"剩余订单数: {after_rows}")

# 2. 金额字段转数字
money_cols = [
    "product_amount",
    "payable_amount",
    "total_discount",
    "platform_discount",
    "merchant_discount",
    "creator_discount",
    "merchant_price_adjustment",
    "payment_discount",
    "service_fee",
    "red_packet_deduction"
]

for col in money_cols:
    full_df[col] = pd.to_numeric(full_df[col], errors="coerce")

print("\n金额字段转换完成")

# 3. 时间字段转 datetime
full_df["completed_at"] = pd.to_datetime(
    full_df["completed_at"],
    errors="coerce"
)

print("时间字段转换完成")

# 4. 删除关键字段为空的数据
before_clean = full_df.shape[0]

full_df = full_df.dropna(
    subset=[
        "sub_order_id",
        "product_name",
        "quantity",
        "payable_amount"
    ]
)

after_clean = full_df.shape[0]

print(f"\n删除关键字段缺失记录: {before_clean - after_clean}")
print(f"清洗后总记录数: {after_clean}")

print("\n" + "=" * 50)
print("全年总行数:", full_df.shape[0])
print("全年总列数:", full_df.shape[1])
print("=" * 50)
print("\n开始数据质量检查...")

# 缺失值统计
print("\n缺失值统计:")
print(full_df.isnull().sum())

# 重复订单检查
duplicate_orders = full_df["sub_order_id"].duplicated().sum()
print("\n重复子订单数:", duplicate_orders)

# 数据类型检查
print("\n字段类型:")
print(full_df.dtypes)

# 商品数量异常检查
print("\n商品数量描述:")
print(full_df["quantity"].describe())

# 导出合并结果
full_df.to_csv("../data/processed/all_orders_2025.csv", index=False)

print("已保存: all_orders_2025.csv")

pd.concat(all_data)

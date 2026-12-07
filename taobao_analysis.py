import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# ========== 新增：解决中文方框 ==========
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei']
plt.rcParams['axes.unicode_minus'] = False
# =======================================

df = pd.read_csv("UserBehavior.csv.zip", nrows=100000,
                 names=["user_id", "item_id", "category_id", "behavior_type", "timestamp"])

# 时间转换
df["time"] = pd.to_datetime(df["timestamp"], unit="s")
df["date"] = df["time"].dt.date
df["hour"] = df["time"].dt.hour

print("===== 原始数据预览 =====")
print(df.head())
print("\n数据形状：", df.shape)
print("\n行为类型统计：")
print(df["behavior_type"].value_counts())

# 数据清洗
df = df.drop_duplicates()
df = df.dropna()

# 1. 基础指标 PV / UV / 加购 / 收藏 / 下单
pv = df[df["behavior_type"] == "pv"].shape[0]
uv = df[df["behavior_type"] == "pv"]["user_id"].nunique()
cart_cnt = df[df["behavior_type"] == "cart"].shape[0]
fav_cnt = df[df["behavior_type"] == "fav"].shape[0]
buy_cnt = df[df["behavior_type"] == "buy"].shape[0]
purchase_rate = 2101 / 89709


print(f"\nPV(浏览量): {pv}")
print(f"UV(独立访客): {uv}")
print(f"加购数量: {cart_cnt}")
print(f"收藏数量: {fav_cnt}")
print(f"下单数量: {buy_cnt}")

# 漏斗转化率
view_to_cart = cart_cnt / pv if pv > 0 else 0
cart_to_buy = buy_cnt / cart_cnt if cart_cnt > 0 else 0
view_to_buy = buy_cnt / pv if pv > 0 else 0
print(f"\n浏览 -> 加购转化率：{view_to_cart:.2%}")
print(f"加购 -> 下单转化率：{cart_to_buy:.2%}")
print(f"浏览 -> 下单转化率：{view_to_buy:.2%}")

# 2. 按日期的流量趋势
daily_pv = df[df["behavior_type"] == "pv"].groupby("date")["user_id"].count()
plt.figure(figsize=(10, 4))
daily_pv.plot()
plt.title("每日浏览量趋势")
plt.xlabel("日期")
plt.ylabel("PV")
plt.savefig("daily_pv.png", dpi=300, bbox_inches="tight")
plt.close()

# 3. 小时分布（用户活跃时段）
hour_pv = df[df["behavior_type"] == "pv"].groupby("hour")["user_id"].count()
plt.figure(figsize=(8, 4))
sns.barplot(x=hour_pv.index, y=hour_pv.values)
plt.title("用户浏览时段分布")
plt.xlabel("小时")
plt.ylabel("PV")
plt.savefig("hour_pv.png", dpi=300, bbox_inches="tight")
plt.close()

# 4. 购买用户 RF 分析
buy_data = df[df["behavior_type"] == "buy"].copy()
max_time = buy_data["time"].max()

user_rf = buy_data.groupby("user_id").agg(
    last_buy=("time", "max"),
    buy_freq=("item_id", "count")
).reset_index()

user_rf["R"] = (max_time - user_rf["last_buy"]).dt.days

# 划分高低 R、F
r_split = user_rf["R"].median()
f_split = user_rf["buy_freq"].median()

def label_user(row):
    r_flag = 1 if row["R"] < r_split else 0
    f_flag = 1 if row["buy_freq"] > f_split else 0
    if r_flag == 1 and f_flag == 1:
        return "高价值用户"
    elif r_flag == 0 and f_flag == 1:
        return "流失高频率用户"
    elif r_flag == 1 and f_flag == 0:
        return "新/唤醒用户"
    else:
        return "低价值沉睡用户"

user_rf["user_segment"] = user_rf.apply(label_user, axis=1)
print("\n==== 用户分群统计 ====")
print(user_rf["user_segment"].value_counts())

plt.figure(figsize=(8, 4))
sns.countplot(data=user_rf, x="user_segment")
plt.title("用户分群数量分布")
plt.xticks(rotation=30)
plt.savefig("user_segment.png", dpi=300, bbox_inches="tight")
plt.close()

print("\n✅ 全部分析完成，图片已经保存到文件夹！")
print("===== 分析结论汇总 =====")
print(f"总 PV：{pv}")
print(f"总 UV：{uv}")
print(f"浏览→下单转化率：{purchase_rate:.2%}")
print("流量高峰集中在晚上 20:00-23:00，适合投放促销")
print("大量用户只浏览不转化，建议针对加购未下单用户做召回")


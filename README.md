# Taobao User Behavior Analysis
## Project Overview
本项目基于阿里天池公开淘宝用户行为数据集，完成电商用户行为漏斗分析、时间流量规律挖掘、用户价值分层，识别高价值用户与流失风险用户，输出可落地的电商运营建议。
This project analyzes public Taobao user behavior dataset from Alibaba Tianchi. It builds user behavior funnel, discovers traffic patterns and segments users, to identify high-value users and churn-risk users and provide operational recommendations.

## Dataset
 - Source：Alibaba Tianchi UserBehavior Dataset（抽样子集，10万条）
 - Time range：2017-11-24 ~ 2017-12-03
 - Fields：user_id, item_id, category_id, behavior_type, timestamp
 - Data volume：100,000 records
 - Note：原始完整数据集体量巨大，仓库上传抽样子集用于演示，完整原始数据可在天池平台下载。

## Tech Stack
Python, Pandas, Matplotlib, Seaborn

## Analysis Pipeline
1. Data cleaning：去重、过滤无效时间戳、剔除异常脏数据
2. Core metrics：计算 PV、UV、浏览-收藏-加购-下单转化漏斗指标
3. Time pattern analysis：按日、按小时统计用户活跃规律
4. User segmentation：基于用户行为特征做 RF 分层，划分用户群体
5. Visualization & business interpretation：可视化 + 业务解读

## Key Findings
1. 样本数据流量高峰集中在晚间时段，符合电商用户休闲购物习惯
2. PV（浏览量）：89709，UV（独立访客）：980
3. 浏览 → 加购转化率：6.07%；加购 → 下单转化率：38.58%；浏览 → 下单转化率：2.34%
4. 用户分群结果：
   低价值沉睡用户：239 人
   高价值用户：163 人
   新/唤醒用户：140 人
   流失高频率用户：129 人
5. 业务解读：
   最大流失发生在【浏览→加购】环节，大量用户只浏览不加入购物车，是主要转化瓶颈；
   一旦用户加入购物车，后续下单转化表现较好；
   沉睡用户数量最多，可以设计优惠券、商品推送做用户召回。

## Visualization
![Daily PV Trend](daily_pv.png)
![Hourly Activity](hour_pv.png)
![User Segmentation Result](user_segment.png)

## How to run
Install dependencies
pip install pandas numpy matplotlib seaborn
Run script
python taobao_analysis.py

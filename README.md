# 电商平台用户消费行为数据分析
## 项目简介
基于淘宝公开用户行为数据集，完成电商用户行为漏斗分析、时间流量分析、RF 用户价值分群，挖掘用户浏览、收藏、加购、购买行为规律，为运营策略提供参考，适合数据分析实习项目。

## 技术栈
Python | Pandas | Matplotlib | Seaborn

## 分析内容
1. 数据清洗：去重、缺失值处理、时间戳转换
2. 核心指标：PV、UV、收藏、加购、下单量，计算转化漏斗
3. 流量分析：每日浏览趋势、24小时用户活跃时段分布
4. 用户分群：RF 模型划分四类用户（高价值、流失高频、新唤醒、低价值沉睡）

## 结果可视化
- daily_pv.png：每日浏览量趋势
- hour_pv.png：用户时段分布
- user_segment.png：用户分群统计

## 运行方式
1. 安装依赖
pip install pandas numpy matplotlib seaborn
2. 运行脚本
python taobao_analysis.py


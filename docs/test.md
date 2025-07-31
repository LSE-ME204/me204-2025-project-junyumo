---
title: "Quarto Basics"
format:
  html:
    code-fold: true
---

## 社群参与率分析

下图展示了不同社群对不同政治偏见新闻来源的参与率对比。

```{python}
#| label: fig-engagement-chart
#| fig-cap: "各社群对不同偏见新闻来源的参与率对比"
#| echo: false

import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine

# --- 请确保这里的数据库连接是正确的 ---
# 例如，如果您的数据库文件名为 reddit_community.db 且在同一文件夹下
engine = create_engine('sqlite:///reddit_community.db')

# 1. 从数据库获取数据
query_by_consist = """
WITH PostStats AS (
    SELECT
        p.post_id,
        p.community,
        p.bias,
        p.post_score,
        p.upvote_ratio,
        COUNT(c.comment_id) AS comment_count
    FROM posts p
    LEFT JOIN comments c ON p.post_id = c.post_id
    GROUP BY p.post_id, p.community, p.bias, p.post_score, p.upvote_ratio
)
SELECT
    community,
    bias,
    AVG(comment_count) AS Enagement_rate,
    SUM(comment_count) AS total_comments,
    AVG(post_score) AS mean_post_score,
    COUNT(post_id) AS post_count,
    AVG(upvote_ratio) AS Mean_Like_rate
FROM PostStats
GROUP BY community, bias
ORDER BY community, Enagement_rate DESC;
"""
df_by_consist = pd.read_sql(query_by_consist, engine).round(1)

# 2. 使用 Plotly Express 创建交互式图表
color_map = {
    'left': 'rgba(59, 130, 246, 0.9)',
    'left-center': 'rgba(96, 165, 250, 0.9)',
    'neutral': 'rgba(107, 114, 128, 0.9)',
    'right-center': 'rgba(248, 113, 113, 0.9)',
    'right': 'rgba(239, 68, 68, 0.9)'
}

fig = px.bar(
    df_by_consist,
    x="community",
    y="Enagement_rate",
    color="bias",
    barmode="group",
    labels={
        "community": "社群 (Community)",
        "Enagement_rate": "参与率 (Engagement Rate %)",
        "bias": "新闻来源偏见"
    },
    title="各社群对不同偏见新闻来源的参与率对比",
    color_discrete_map=color_map,
    category_orders={"bias": ['left', 'left-center', 'neutral', 'right-center', 'right']}
)

fig.update_layout(
    title_x=0.5,
    font=dict(family="Inter, sans-serif", size=14),
    legend_title_text='偏见 (Bias)'
)

# 在 Quarto 中，只需在最后一行调用 fig 即可显示图表
fig.show()
```
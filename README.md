# Leaderboard 数据

此目录存储排行榜的所有评测记录。

## 格式

每条记录是一个 JSON 文件，格式与 report.json 相同：

```json
{
  "agent": "claude-code",
  "model": "glm-5.1",
  "total_score": 0.37,
  "total_tokens": 98134,
  "results": [...]
}
```

## 提交流程

1. 用户运行 `ciyuan test` 生成 report.json
2. 通过 GitHub Issue 提交
3. 维护者审核后放入此目录
4. 网站排行榜自动更新

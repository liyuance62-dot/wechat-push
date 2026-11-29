# 每日微信推送

每天北京时间 07:30 通过 GitHub Actions 和 Server 酱推送学习简报。

内容包括：10 个雅思单词及复查提示、股市概念、工程管理概念、10 月 19 日前的东北林业大学双语面试练习，以及 11 月 14 日前的中国大学生数学竞赛（CMC）初赛题目。

在 GitHub 仓库 Settings → Secrets and variables → Actions 添加 SERVERCHAN_SENDKEY。进入 Actions → 每日微信推送 → Run workflow 可手动测试。

## 运行

本地执行 `python push.py`（需先设置环境变量 `SERVERCHAN_SENDKEY`）。

# 每日微信推送

使用 GitHub Actions 每天北京时间 07:30 调用 Server 酱，将消息推送到微信。

## 一次性配置

1. 在 Server 酱获取 SendKey。
2. 打开 GitHub 仓库的 **Settings → Secrets and variables → Actions**。
3. 新建仓库 Secret：

   - Name：`SERVERCHAN_SENDKEY`
   - Secret：粘贴 Server 酱 SendKey

不要把 SendKey 写入代码或提交到仓库。

## 修改推送内容

编辑 [config.json](config.json)：

```json
{
  "title": "每日提醒",
  "body": "早上好，别忘了完成今天的计划。"
}
```

修改后提交，下一次定时运行会使用新内容。日期和星期由脚本按北京时间自动生成。

## 手动测试

进入 GitHub 仓库的 **Actions → 每日微信推送 → Run workflow**，点击运行即可。

GitHub Actions 的定时任务偶尔会延迟几分钟，这是平台调度特性；每天 07:30 是目标时间。

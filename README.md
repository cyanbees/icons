# cyanbees 图标库

Rex 图标库，收录 AV 厂商与站点 Logo，共 59 个图标。

## Rex 订阅地址

```
https://raw.githubusercontent.com/cyanbees/icons/main/rexicon.json
```

在 Rex 里添加上面的订阅地址即可使用，刷新订阅可获取最新图标。

## 仓库结构

- `Logo/`：图标图片，文件名即显示名
- `rexicon.json`：Rex 订阅文件（库名「cyanbees 图标库」）
- `Logo.json`：同一份图标索引（库名 `PDBLogo`，兼容旧引用）
- `index.html`：图标预览 / 搜索页，点卡片复制图片 URL
- `scripts/build.py` + `config.json`：扫描 `Logo/` 重新生成两个 JSON，自动跳过损坏或占位文件

## 添加图标

1. 把 PNG 放进 `Logo/`，文件名即显示名，建议方形图。
2. 运行 `python3 scripts/build.py` 重新生成 `rexicon.json` 和 `Logo.json`。
3. 提交图片和两个 JSON。

> 自动构建工作流尚未启用，所以加图后需要手动运行上面的脚本更新 JSON。

## 说明

- 部分图标（如 `BLACKED`、`VIXEN`、`WIFEY`、`DEEPER`、`NaughtyAmerica`）是白字透明底，在深色界面显示正常，在白色背景上看起来像空白。
- 2026-12-12 清理了 20 个失效文件（18 个限流错误文本冒充的 PNG、2 张占位图），并新增 Manko、MissAV、JAVDAY、GetAV、JAVMOVE、123AV、INSAV、KanAV 8 个站点图标；2026-12-15 新增 91Porn。

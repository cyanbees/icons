# cyanbees/icons 适配包

把本包里的文件复制到 `cyanbees/icons` 仓库根目录（覆盖 `Logo.json`），push 即可。
不包含任何别人的图标，只用你仓库 `Logo/` 里现有的图。

## 扫描结果（2026-12-12）

`Logo.json` 72 条，`Logo/` 72 个文件。逐张验了图片内容，失效 20 个：

1. **18 个是假 PNG**：文件内容是同一段 199 字节文本
   `429: Too Many Requests...`（当初下载时被 GitHub 限流，错误文本存成了 .png）：
   `AV_s1`、`Av_dahlia`、`Av_hmn`、`Av_hunter`、`Av_kawaii`、`Av_mfyd`、
   `Av_mird`、`Av_moodyz_mngs`、`Av_premium_beauty`、`Av_wanz`、`Fc2_1`、
   `Jable1`、`Javdb`、`Javdb_1`、`MILFY`、`Missav`、`SEXART`、`TUSHY`
2. **2 个是占位图**：`AliceJapan`、`Crystal` 是同一张 "NOW PRINTING" 占位图，
   不是厂商 Logo。
3. 其余 **52 个有效**（含 `Honnaka`，文件存在且是正常 Logo）。
   `BLACKED`、`VIXEN`、`WIFEY`、`DEEPER`、`NaughtyAmerica` 是白字透明底，
   在深色界面正常显示，不是空白图，保留。

建议把上面 20 个失效文件从仓库 `Logo/` 里删掉；不删也可以，
`scripts/build.py` 会自动跳过它们（校验 PNG 文件头 + 已知占位图哈希）。

## 包里有什么

- `Logo.json`：清理后 52 条（库名仍为 PDBLogo）。
- `rexicon.json`：新增，Rex 订阅用，库名「cyanbees 图标库」，内容相同。
- `scripts/build.py` + `config.json`：扫描 `Logo/` 自动生成两个 JSON，
  自动跳过损坏/占位文件。
- `.github/workflows/build.yml`：往 `Logo/` 推新图后自动重建两个 JSON 并提交。
- `index.html`：可选预览/搜索页（开 GitHub Pages 后可访问）。

## Rex 订阅地址（push 后）

https://raw.githubusercontent.com/cyanbees/icons/main/rexicon.json

## 以后加图标

把 PNG 丢进 `Logo/`，文件名即显示名，push 后 JSON 自动更新。
失效的那 20 个厂商想补图的话，重新下载真图覆盖同名文件即可，
下次构建会自动收录。

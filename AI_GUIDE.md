# AI_GUIDE.md — 给 AI 助手的接手与二次开发说明书

你好，AI 开发者！当你收到这个文件夹时，用户希望你在现有项目基础上进行个性化定制（例如更换城市、新增主题/背景、对接日程/待办/行情/智能家居数据等）。

请**务必先通读本说明书**，尤其是第 4 节的 **iOS 10 / 32 位老设备防白屏铁律**，否则任何现代前端写法都会直接导致老 iPad / iPhone 5C 白屏或渲染异常。

---

## 1. 项目定位与文件结构

这是一个专为 **iOS 9 / iOS 10 老旧 32 位苹果设备（iPad 4、iPhone 5C 等）** 设计的零 App 全屏桌面时钟、天气瓶与任务看板套件。

| 文件 | 职责 |
|---|---|
| `index.html` | **iPad / 平板端前端**（适配 4:3 大屏，含 3D 翻页时钟、大号天气胶囊、大号年月日星期、25 分钟番茄钟、可切换任务看板、10 套主题 × 10 套动态 Canvas 背景） |
| `5c.html` | **iPhone 5C / 小屏挂墙端前端**（适配 `320×568` 竖屏与 `568×320` 横屏，上半屏超大号天气主视觉 + 下半屏紧凑 3D 翻页时钟，同样支持 10 套主题 × 10 套动态背景） |
| `clock_server.py` | **跨平台轻量后端**（纯 Python 3 标准库，零外部依赖，监听 `0.0.0.0:8766`）。负责托管静态文件、代理缓存 Open-Meteo 实时天气（绕开老 iOS 的 TLS/HTTPS 限制）、提供 `/api/tasks` 读写接口 |
| `config.json` | 端口、天气城市名、经纬度、时区与缓存时长配置 |
| `tasks.json` | 每日计划/任务看板的持久化数据文件 |
| `clock.appcache` | iOS 10 原生 HTML5 Application Cache 离线缓存清单 |

---

## 2. 后端 API 协议（`clock_server.py`）

- **`GET /api/weather`**
  返回 JSON：
  ```json
  {
    "ok": true,
    "city": "北京",
    "temp": -4,
    "humidity": 38,
    "desc": "晴",
    "icon": "☀",
    "tmin": -6,
    "tmax": 0,
    "updated": "22:30"
  }
  ```
- **`GET /api/tasks`**
  返回 `tasks.json` 内容：`{"updated": "...", "tasks": [{"id": 1, "title": "...", "pri": "高", "done": false, "progress": 0}]}`
- **`POST /api/tasks`**（`Content-Type: application/json`）
  - 切换完成状态：`{"action": "toggle", "id": 1}`
  - 新增任务：`{"action": "add", "title": "新任务", "pri": "高"}`
  - 更新任务：`{"action": "update", "id": 1, "title": "...", "progress": 80}`

---

## 3. 主题与背景架构说明

- 主题数组 `var themes = [...]` 共 10 套，每项包含：
  - `cls`：挂在 `document.body.className` 上的主题类名；
  - `name`：按钮显示名；
  - `defaultBg`：切换该主题时自动联动的默认绝配背景 `key`；
  - `starColor` / `meteorColors`：动态背景 Canvas 的跟随配色板。
- 背景数组 `var bgModes = [...]` 共 10 套，用户点击「主题」时自动切换整套搭配，点击「背景」时可单独自由混搭，并分别持久化至 `localStorage`。

---

## 4. iOS 10 / 老 WebKit 防白屏铁律（血泪踩坑总结，严禁违反！）

1. **JavaScript 必须严格使用 ES5**：
   - 只允许 `var`、`function () {}`、`XMLHttpRequest`、字符串拼接；
   - **严禁使用**：`let`、`const`、箭头函数 `=>`、`fetch()`、`async/await`、模板字符串 `` `${}` ``、可选链 `?.`、解构赋值。
   - **改完后务必自检**：在 macOS 上可用系统自带 Safari 引擎验证零语法错误：
     ```bash
     /System/Library/Frameworks/JavaScriptCore.framework/Versions/A/Helpers/jsc <extracted_js_file>
     ```
2. **严禁对 3D 翻页文字使用 `-webkit-text-fill-color: transparent`**：
   - 在 iOS 10 WebKit 的 `backface-visibility: hidden` + `overflow: hidden` 3D 图层中，`-webkit-background-clip: text` 会失效而 `transparent` 生效，导致数字彻底隐身。如需多色彩虹字，请保持当前的 `<span class="d0">`/`<span class="d1">` 纯实色分段渲染方案。
3. **严禁在 3D `rotateX` 关键帧动画里使用 `filter: brightness(...)`**：
   - iOS 10 WebKit 会在 3D 合成层触发色彩混合 Bug，导致翻页瞬间闪色/串色。
4. **必须保留防电话号码自动识别**：
   - `<meta name="format-detection" content="telephone=no, date=no, address=no, email=no">` 与 `a[href^="tel"]` 样式锁死不可删除，否则 Safari 会把 `22`、`30` 等数字自动变成**蓝色带下划线的电话超链接**。
5. **CSS 布局与渐变必须带 `-webkit-` 前缀**：
   - Flex 布局同时写 `-webkit-flex` 和 `flex`，**不要依赖 `gap`、`aspect-ratio`、`backdrop-filter`**；
   - 主题卡片渐变必须同时写纯色兜底 + `-webkit-linear-gradient` + 标准 `linear-gradient`。
6. **每次修改 `index.html` 或 `5c.html` 后，必须递增 `clock.appcache` 版本号**：
   - 例如 `# v4.2.0-final` → `# v4.2.1`，并提醒用户在老设备 Safari 里**连续刷新两次**（第一次后台拉取新缓存，第二次生效）。若新增后端 API，必须加入 `clock.appcache` 的 `NETWORK:` 段。
7. **老设备性能红线**：
   - iPad 4 / iPhone 5C 为 2012–2013 年 32 位双核芯片，Canvas 动画请控制在 `20~25fps`（`setTimeout(..., 40~45)`）、粒子数 ≤ 50，避免高耗电与发热卡顿。

---

## 5. 常见用户定制指令速查

- **“帮我把天气改成 XX 市/区”**：直接修改 `config.json` 中的 `city`、`latitude`、`longitude`，重启 `clock_server.py` 即可。
- **“帮我加一套新主题”**：在 CSS 中新增 `body.theme-xxx` 规则（记得同时覆盖 `.weather-pill`、`.half-top`、`.half-bottom`、`.num`、`.progress-fill`、`.date-line`、`.task-row`），并在 `themes` 数组中追加一项，最后递增 `clock.appcache`。
- **“帮我把我的日程/待办接进去”**：保持 `tasks.json` 的 JSON 结构或扩展 `clock_server.py` 的 `/api/tasks` 接口即可，前端每 30 秒自动轮询刷新。

---

## 6. v4.2 双模自动兜底机制说明
- 前端检测当前若托管在 `github.io` / `file://`，或 `/api/weather`、`/api/tasks` 超时（3.5s）/ 返回非 200：
  - **天气**：自动降级通过 `XMLHttpRequest` 直连 Open-Meteo（支持 `?city=...&lat=...&lon=...` URL 参数覆盖默认城市）；
  - **任务看板**：自动降级读写 `localStorage["flip_local_tasks"]`，看板标题栏内置 `+ 新增` 按钮。
- 本地运行 `clock_server.py` 时行为不变，优先走本地 HTTP 接口。

---

## 7. v4.2 离线白噪音引擎说明
- 内置纯 ES5 Web Audio 合成引擎（`window.AudioContext || window.webkitAudioContext`），通过用户点击 `btnSound` 解锁音频上下文，零外部音频资源依赖。

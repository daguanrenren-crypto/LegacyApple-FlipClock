# LegacyApple-FlipClock v4.2（老苹果设备复活计划）

![iPad 4 实拍：复古辉光 + 篝火夜](cover.jpg)

**在线演示（不用下载，点开就能看）：https://daguanrenren-crypto.github.io/LegacyApple-FlipClock/**（iPhone 5C 版：https://daguanrenren-crypto.github.io/LegacyApple-FlipClock/5c.html ）

> v4.2 双模：在线演示版天气直连 Open-Meteo、任务存设备本地，不用开电脑全功能可用；本地版依然优先走 clock_server.py。新增离线白噪音：壁炉火 / 淅沥雨 / 海浪 / 冬夜风。

让吃灰的 **iPad 2/3/4、iPad mini 1/2、iPhone 4S/5/5C/5S/6（iOS 9 / iOS 10 等 32 位老设备）** 零越狱、零 App 侧装、永不过期，一键变身：
- **桌面 3D 机械翻页数字时钟**（支持真 3D 翻页、番茄钟、强制北京时间）
- **挂墙电子天气瓶**（iPhone 5C 专属竖/横屏适配，自动拉取免费 Open-Meteo 实时天气）
- **每日计划 / 任务看板**（支持在 iPad 上直接轻点打勾同步）

## English

Turn a dusty iPad 2/3/4, iPad mini 1/2, or iPhone 4S/5/5C/5S/6 (iOS 9/10, 32-bit) into a desk 3D flip clock, wall weather display, and daily task board. No jailbreak, no sideloading, never expires: just open it in Safari and Add to Home Screen.

- Live demo: https://daguanrenren-crypto.github.io/LegacyApple-FlipClock/ (5C version: /5c.html). The demo is fully functional without a computer: weather via Open-Meteo, tasks in localStorage.
- Offline ambient sound engine (Web Audio, no audio files): fireplace, rain, ocean, winter wind.
- 10 themes x 10 animated backgrounds; zero-dependency Python 3 server for local mode.
- Download the zip from Releases, edit your city in config.json, run `python3 clock_server.py`, open your LAN IP:8766 in Safari. LAN only.

---

## 核心特性
- **零 App、零越狱、不过期**：老设备 Safari 打开后点「添加到主屏幕」，即可无地址栏全屏运行，带 iOS 10 原生离线缓存（断网照常走字）。
- **10 套高定主题 × 10 套动态背景（一键换整套，也可自由混搭）**：
  1. 🍎 **苹果彩虹** × 🌌 **极光波**（6 位数字实色真彩虹 + 流动北极光）
  2. 💗 **活动玫粉** × 🌸 **春·樱花**（Apple Watch 活动环电光玫粉 + 旋转樱花雨）
  3. 🧡 **爱马仕橙** × 🍁 **秋·枫叶**（Hermès 暖橙皮具质感 + 深秋红枫落叶）
  4. 💎 **蒂芙尼蓝** × ❄️ **冬·大雪**（Pantone 1837 松石蓝 + 大朵旋转雪花）
  5. 🌌 **午夜深空** × 🌠 **流星雨**（苹果午夜蓝 + 渐变彗尾流星雨）
  6. ✨ **星光钛金** × ⭐ **闪星星**（香槟钛金 + 漂浮微闪星尘）
  7. 💜 **暗夜深紫** × ✨ **夏·萤火**（iPhone 暗夜紫 + 夏夜呼吸萤火虫）
  8. ⚡ **赛博霓虹** × ⬛ **纯黑极简**（电光青蓝霓虹 + 省电纯黑）
  9. 🔥 **复古辉光** × 🔥 **篝火夜**（苏联琥珀橙辉光管 + 特斯拉柔光壁炉篝火）
  10. 💻 **黑客矩阵** × 🟩 **矩阵雨**（荧光绿等宽终端 + 黑客帝国代码雨）
- **零第三方依赖**：服务端纯 Python 3 标准库实现，Mac / Windows / Linux / 树莓派 / NAS 均可直接运行，空闲 CPU 占用约 0%。

---

## 3 分钟快速上手

### 1. 修改你所在的城市（可选）
打开 `config.json`，把城市名和经纬度改成你所在城市（默认北京）：
```json
{
  "port": 8766,
  "city": "北京",
  "latitude": 39.9042,
  "longitude": 116.4074,
  "timezone": "Asia/Shanghai",
  "cache_ttl_seconds": 1200
}
```

### 2. 启动本地轻量服务
在当前目录打开终端（Mac 终端 / Windows PowerShell / Linux Shell），执行：
```bash
python3 clock_server.py
```
*(Windows 如果命令是 `python` 则执行 `python clock_server.py`)*

### 3. 在老设备上打开并全屏
确保老苹果设备与电脑在**同一个 Wi-Fi 局域网**下，查一下电脑局域网 IP（例如 `192.168.1.100`）：
- **iPad 端（桌面时钟 + 任务看板）**：Safari 访问 `http://<电脑IP>:8766/`
- **iPhone 5C / 小屏老机（挂墙天气瓶）**：Safari 访问 `http://<电脑IP>:8766/5c.html`
- **变成真全屏桌面 App**：点 Safari 分享按钮 → **添加到主屏幕** → 回桌面点图标打开！
- **建议设置**：去老设备 `设置 → 显示与亮度 → 自动锁定` 改为 **永不**，插电摆桌面/挂墙即可。

### 4. 如何修改每日任务
直接编辑 `tasks.json`，或者在 iPad 上切到「看板」视图直接轻点任务打勾，数据自动双向同步。

---

## 给 AI 接手二次开发
如果你打算让 AI（ChatGPT / Claude / Antigravity / Cursor 等）帮你改成自己的专属版本，直接把整个文件夹和 **`AI_GUIDE.md`** 一起喂给 AI 即可，里面写全了 iOS 10 老设备的全部避坑红线！

---

## v4.2 新增：免部署纯网页模式（GitHub Pages 直接用，不用开电脑！）
- 开启 **GitHub Pages** 后，直接访问网页即可获得 **100% 完整功能**：
  - **实时天气**：无本地后端时自动直连免费开源 Open-Meteo 接口；还支持通过网址参数自定义城市，例如：
    `https://<你的用户名>.github.io/<仓库名>/?city=上海&lat=31.23&lon=121.47`
  - **任务看板**：无本地后端时自动降级为设备本地 `localStorage` 持久化，支持直接在页面点 **`+ 新增`** 添加任务和轻点打勾完成；
  - **本地优先**：在电脑/NAS 上运行 `clock_server.py` 时，依然优先走本地服务（方便跨设备同步任务，且纯 HTTP 通杀未装现代根证书的裸机 iOS 10）。

---

## v4.2 新增：零音频文件离线氛围白噪音引擎
- 基于 iOS 10 原生 Web Audio API 实时程序合成，**无需下载任何 MP3、断网可无限循环播放**；
- 底部悬浮条点击 **`音效`** 按钮一键切换 4 种自然白噪音：
  - 🔥 **壁炉火**（低频暖炉轰鸣 + 随机木柴劈啪爆裂声，绝配「篝火夜」）
  - 🌧 **淅沥雨**（柔和绵密窗外小雨）
  - 🌊 **海浪声**（7.7 秒潮汐周期起伏的海浪拍岸）
  - 🌬 **冬夜风**（柔和共振微风，绝配「冬·大雪」）

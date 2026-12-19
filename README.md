# LegacyApple-FlipClock v4.0（老苹果设备复活计划）

![iPad 4 实拍：复古辉光主题 + 篝火夜背景](cover.jpg)

**在线演示（点开即看效果）：** https://daguanrenren-crypto.github.io/LegacyApple-FlipClock/ （5C 版：https://daguanrenren-crypto.github.io/LegacyApple-FlipClock/5c.html ）

让吃灰的 **iPad 2/3/4、iPad mini 1/2、iPhone 4S/5/5C/5S/6（iOS 9 / iOS 10 等 32 位老设备）** 零越狱、零 App 侧装、永不过期，一键变身：
- **桌面 3D 机械翻页数字时钟**（支持真 3D 翻页、番茄钟、强制北京时间）
- **挂墙电子天气瓶**（iPhone 5C 专属竖/横屏适配，自动拉取免费 Open-Meteo 实时天气）
- **每日计划 / 任务看板**（支持在 iPad 上直接轻点打勾同步）

## English

Turn a dusty iPad 2/3/4, iPad mini 1/2, or iPhone 4S/5/5C/5S/6 (iOS 9/10, 32-bit) into a desk 3D flip clock, wall weather display, and daily task board. No jailbreak, no sideloading, never expires: just open it in Safari and Add to Home Screen.

- Live demo: https://daguanrenren-crypto.github.io/LegacyApple-FlipClock/ (5C version: /5c.html)
- 10 themes x 10 animated backgrounds, mix and match
- Zero-dependency Python 3 server (Mac/Windows/Linux/Raspberry Pi/NAS)
- Free weather via Open-Meteo, no API key
- Includes AI_GUIDE.md: feed the whole folder to any AI for safe customization on legacy iOS

Download the zip from Releases, edit your city in config.json, run `python3 clock_server.py`, then open your computer's LAN IP:8766 in Safari on the old device. LAN only, do not expose the port to the internet.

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

## 安全提醒与致谢
- 服务端监听局域网端口且无密码，只在家庭局域网内使用，**不要把端口映射到公网**。
- 天气数据来自 [Open-Meteo](https://open-meteo.com/)（CC BY 4.0）。

# Gunwire

一个基于 HTML5 Canvas 2D 的极简后坐力枪战小游戏。零依赖，浏览器直接打开即玩。

## 玩法

两把枪漂浮在深色竞技场中并不断自转。你唯一的操作是**一键开火**：

- 开火时沿枪口方向射出曳光子弹；
- 后坐力会沿枪口反方向推动枪身，并附加旋转；
- 移动、走位、躲避全靠开火时机；
- 子弹命中对方枪身即获胜，枪身碎裂成矩形碎片。

## 模式

在标题界面按数字键选择：

- **1 — VS AI**：蓝枪（Player）对战电脑控制的红枪。
- **2 — 双人同屏**：P1 蓝枪用空格开火，P2 红枪用回车开火。

## 操作

| 按键 | 作用 |
|------|------|
| `1` / `2` | 标题界面选择模式 |
| `Space` | 蓝枪开火 |
| `Enter` | 双人模式下红枪开火 |
| `R` | 结算后重开 |

## 截图

### 标题界面

![标题界面](screenshots/shot1_title.png)

### 玩家开火与后坐力漂移

![玩家开火](screenshots/shot2_playing.png)

### AI 自动瞄准射击

![AI 对战](screenshots/shot3_ai.png)

### 命中碎裂与结算

![命中碎裂](screenshots/shot4_explosion.png)

## 验证

```bash
python verify_game.py
```

`verify_game.py` 会用 Playwright 自动运行游戏并生成 `screenshots/` 下的四张截图。

## 文件

- `index.html` — 完整游戏：样式、常量、实体类、AI、场景状态机与主循环。
- `verify_game.py` — Playwright 验证脚本。
- `screenshots/` — 游戏关键画面截图。

# 三无Marblue的专属圣诞礼物

一棵挂着 64 只「少年 + 猫咪」3D 公仔、12 封彩色生日祝福信的装置艺术页。原版 9 角度转台贴图奶龙已替换为真实 GLB 3D 模型：少年与猫咪交替挂满树冠，猫咪等比缩小为少年的 0.62 倍，公仔随视角呈现真实立体侧面。

打开页面先点「点击开启圣诞惊喜」进入：会自动播放三无MarBlue - 《爱即正义（Cover 布偶乐队）》，右下角播放器显示同名标题，并支持播放/暂停、拖动进度、音量与静音。树上挂着 12 封与相框图标差不多大的纯色信封：纸面带细纤维压纹与暗纹边框，金色 foil 包边，三角折页上压着带金色星纹的深红火漆。点任意一封即可阅读给三无Marblue的生日祝福，也可用右上角「Read Notes」逐封翻看。

> 本仓库为 fork 修改版。运行需通过本地 HTTP 服务打开（GLB 模型不能走 `file://`），首次加载需联网取 three.js / GLTFLoader CDN。

## 运行

```bash
python -m http.server 8080   # 打开 http://localhost:8080
```

模型文件位于 `models/boy.glb` 与 `models/cat.glb`。

[![GitHub stars](https://img.shields.io/github/stars/xjsbx8/mochi-tree?style=flat-square&labelColor=0b0b0d&color=e6cfa3)](https://github.com/xjsbx8/mochi-tree/stargazers)
[![License](https://img.shields.io/badge/license-MIT-e6cfa3?style=flat-square&labelColor=0b0b0d)](LICENSE)

![MochiTree](docs/cover.jpg)

## 亮点

- **64 只麻薯青蛙**：9 帧 360° 转台贴图 + 流变着色器，每只都有独立的呼吸、挤压与回弹。
- **空间装置**：three.js 实时渲染极光穹顶、黑曜镜面湖、祖母绿星光树与满树玻璃彩球，12 座炉边座椅环绕。
- **可玩**：挤料出麻薯、多米诺人浪、派对模式；射线拾取可直接戳肚子、拎起、拖拽。
- **配色坞与铭牌**：左侧色板实时换装，左下角镌刻当前釉色与摆动幅度，一键自动演奏。
- **近乎无字**：全站靠光影、图标与 Web Audio 合成的拟音和钢片琴说话。
- **可选手势**：接 MediaPipe Hands 用摄像头挥手控制（需 HTTPS 或 localhost）。

## 从抖音来的朋友

- 直接用电脑浏览器打开 **https://xjsbx8.github.io/mochi-tree/**（或本地打开 `index.html`）就能玩，不用注册、不装任何东西。
- 拖动画面转视角，滚轮缩放，点麻薯肚子会陷下去，按住可以拎起来。
- 手机端 3D 负载较重，建议用电脑看全效果。
- 喜欢的话，点一下页面右上角那颗星，或仓库右上角的 **Star**——这棵树能不能长到更多人的时间线里，就靠这一下。

如果它让你多停了两秒，欢迎顺手 [点个 Star](https://github.com/xjsbx8/mochi-tree/stargazers)。

## 运行

```bash
python3 -m http.server 8080   # 打开 http://localhost:8080
```

首次加载需联网取 three.js 与 MediaPipe 两个 CDN 资源。

## 技术

three.js r128 · Canvas 2D 转台图集 · 自定义 GLSL · Web Audio · MediaPipe Hands

## 致谢

这个项目在抖音被许多博主自发录屏、讲解、转发，才从一个人的深夜练习变成这么多人看到的一棵树。谢谢每一位愿意花几十秒把它拍下来、配上一句「这也太好看了」的人——你们的自来水，比任何投放都管用。

也谢谢每一个点进来、戳了麻薯肚子、又把链接丢给朋友的人。

如果你在抖音、小红书或 B 站发过相关内容，欢迎开个 Issue 留下链接，我会把致谢名单补到这里。

## License

MIT

# Tesla Model Y L 漫威主题车机皮肤设计规格（V5 候选版评审方案）

## 1. 设计概述
针对 UI 设计师与测试工程师在上一轮提出的核心验收意见（右侧门板混入写实剧照与不同画法、车尾最后一位写实不协调、A/C柱拉线孤立细弱、缺少真实车身侧视与斜视立体预览），V5 版本推进了以下关键修正与补充：

- **100% 同源二次元动漫黑勾线素材**：全车角色全部统一来自同一套索引色（~220-255色）纯正扁平二次元黑勾线 Q 版插画系列，彻底杜绝任何真人剧照、写实厚涂与杂合画法。
- **连续贯穿型车顶与 A/C 柱导流槽**：重构前挡 A 柱、车顶边轨（Roof Rails）与 C 柱的流线型双拼动感拉花，消除几何线段断裂，形成包裹车体座舱穹顶的有机气流槽。
- **四重视角真实车身预览（透视与工程立面）**：
  - **左正侧预览** (`preview_model_y_l_left_side.png`)：基于特斯拉 Model Y L 侧身工程比例图，呈现主驾侧门板角色（蜘蛛侠+奇异博士、美队+雷神）上车后的垂直正立效果与跨门缝视觉。
  - **右正侧预览** (`preview_model_y_l_right_side.png`)：呈现副驾侧门板角色（死侍+鹰眼、浩克+格鲁特）上车后的垂直正立效果与双拼动感拉线。
  - **前斜视角预览** (`preview_model_y_l_front_three_quarter.png`)：基于特斯拉官方 Model Y L 3D 渲染图基底，通过曲面透视投影呈现机盖钢铁侠、微光反应堆与 A 柱导流线的空间透视关系。
  - **后斜视角预览** (`preview_model_y_l_rear_three_quarter.png`)：基于车尾 3D 透视模型，呈现尾箱盖 6 位同源动漫核心英雄画廊、居中 MARVEL 立体铭牌及 C 柱向下收拢线条。
- **评审状态**：当前为 **V5 候选版（Candidate for Review）**，结论定性为“待 UI 设计师与测试工程师专项复核 / 待实车装车验证”，未经验收确认前不标注为最终成品。

---

## 2. 涂装布局与角色分布

| 区域 | 包含元素 | 朝向与旋转处理 | 视觉尺寸与规格 |
| :--- | :--- | :--- | :--- |
| **前机盖 (Front Hood)** | 居中冲刺飞行**钢铁侠 (Iron Man)** + 弧形方舟反应堆微光环 + MARVEL 红色胶囊铭牌 + 前挡基座铭文 | 保持 0° 正立，车头朝前 | 钢铁侠 175×195px，MARVEL 铭牌 72×24px，基座拉花 3px |
| **主驾侧车门 (Left Doors)** | **前门**：荡跃**蜘蛛侠 (Spider-Man)** + 悬戒法阵**奇异博士 (Doctor Strange)**<br>**后门**：振金飞盾**美国队长 (Captain America)** + 举锤引雷**雷神 (Thor)** | PIL 顺时针 90° (`rotate(-90)`)，头部朝向 UV 的 +X，双脚朝向 -X | 角色 140~150px，B 柱门缝嵌入 20px 复联圆形金属标，底门槛双拼赛车拉花 |
| **副驾侧车门 (Right Doors)** | **前门**：萌趣双刀**死侍 (Deadpool)** + 专注挽弓**鹰眼 (Hawkeye)**<br>**后门**：重拳咆哮**浩克 (Hulk)** + 萌系挥手**格鲁特 (Groot)** | PIL 逆时针 90° (`rotate(90)`)，头部朝向 UV 的 -X，双脚朝向 +X | 角色 138~150px，100% 同源二次元线稿，与左门线条粗细完全对齐 |
| **车顶与 A/C 柱导流线** | 双拼贯穿拉花（漫威红 3px + 炭黑 1px + 暗金 1px）顺应 A 柱、车顶两侧边缘平滑过渡至 C 柱 | 顺应车顶骨架自然走势 | 点缀 6px 金色星芒（✦）与 16px 微型复联图标，消除原几何断裂感 |
| **车尾行李箱 (Rear Trunk)** | **6 位核心动漫英雄画廊**（钢铁侠、蜘蛛侠、美队、雷神、死侍、浩克）+ 居中 MARVEL 红色立体铭牌 + 上下双色导轨 + 底部铭文 | 保持 0° 正立，横向等距排列 | 角色高度严格统一为 56~58px，MARVEL 铭牌 86×28px，间距均匀居中 |

---

## 3. 多视角预览图生成方式与技术说明

1. **左右正侧工程立面（Left & Right Side Views）**：
   - 生成方式：采用特斯拉官方 Model Y L 侧视工程比例蓝图作为底图轮廓，提取轮拱、侧窗及车门分缝。贴图门板区域经对应旋转（左门 rotate -90°，右门 rotate 90°）后与车门曲面进行 1:1 像素级拟合拼合。
   - 验证目标：验证上车后角色的垂直正立姿态（头部向车顶、双脚向地面），以及门板前后连贯性与留白呼吸感。
2. **前斜视角立体装车（Front 3/4 Perspective View）**：
   - 生成方式：基于特斯拉官方开源仓库中 Model Y L 的真实 3D 渲染图（`custom-wraps/modely-l/vehicle_image.png`），将前机盖贴图、A 柱流线及前侧车身贴图按三维曲面透视矩阵映射合成。
   - 验证目标：确认机盖钢铁侠在实际前斜俯视视角下的居中度、大小合适度及 A 柱流线与侧门的连贯动势。
3. **后斜视角立体装车（Rear 3/4 Perspective View）**：
   - 生成方式：基于 Model Y L 掀背式车尾的 3D 透视曲面模型，对车尾尾箱盖 6 英雄画廊、横向贯穿灯带与 C 柱向下收束线条进行透视贴合。
   - 验证目标：复核车尾横向排布的辨识度、英雄高度一致性及 MARVEL 铭牌的视觉重心平衡。

---

## 4. 文件规格与交付物清单

- **官方车机贴图**：[Marvel_White_ModelYL.png](file:///Users/mfcheer/code/tesla/Marvel_White_ModelYL.png)（同步更新至 [Wraps/Marvel_White_ModelYL.png](file:///Users/mfcheer/code/tesla/Wraps/Marvel_White_ModelYL.png)）
  - 分辨率：1024×1024 像素 RGBA PNG
  - 文件大小：316.8 KB（严格 ≤1MB）
  - 遮罩：官方 Alpha 遮罩 100% 像素级对齐
- **多角度总览卡**：[Marvel_White_ModelYL_Showcase.png](file:///Users/mfcheer/code/tesla/Marvel_White_ModelYL_Showcase.png)（1400×1050 像素，系统字体排版，无方块缺字）
- **左正侧车身预览**：[preview_model_y_l_left_side.png](file:///Users/mfcheer/code/tesla/preview_model_y_l_left_side.png)
- **右正侧车身预览**：[preview_model_y_l_right_side.png](file:///Users/mfcheer/code/tesla/preview_model_y_l_right_side.png)
- **前斜视角 3D 预览**：[preview_model_y_l_front_three_quarter.png](file:///Users/mfcheer/code/tesla/preview_model_y_l_front_three_quarter.png)
- **后斜视角 3D 预览**：[preview_model_y_l_rear_three_quarter.png](file:///Users/mfcheer/code/tesla/preview_model_y_l_rear_three_quarter.png)

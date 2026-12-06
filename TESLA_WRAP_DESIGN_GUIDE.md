# 特斯拉官方车机 3D 涂装与皮肤设计制作全套规范指南
> **适用对象**：人类设计师、程序员智能体、UI设计师智能体及全流程协作团队。
> **目标**：沉淀统一的设计思路、审美标准、数学朝向法则、技术限制与自动化管线，确保任何新主题（动漫、潮玩、游戏、原创 IP 等）都能稳定输出高水准车机皮肤。

---

## 一、 官方技术指标与工程红线 (Technical Constraints)

根据特斯拉官方开源项目规范（[teslamotors/custom-wraps](https://github.com/teslamotors/custom-wraps)）与车机系统要求，必须严格遵守以下技术硬指标：

| 约束项 | 官方指标要求 | 常见踩坑与注意事项 |
| :--- | :--- | :--- |
| **分辨率 (Resolution)** | 512×512 ~ 1024×1024 像素 | **强力推荐使用 1024×1024**。必须严格采用官方对应车型的 `template.png` 模板尺寸，1 像素都不能有偏差。 |
| **格式 (Format)** | RGBA PNG（保留透明度） | 绝不可导出为 JPG 或无 Alpha 通道的 PNG。车身外的玻璃、车灯、黑底等必须被 Alpha 遮罩擦除为纯透明。 |
| **体积限制 (File Size)** | **严格 ≤ 1 MB** | 贴图超过 1MB 车机玩具箱将直接提示无法载入。建议最终利用 PNG 量化优化压至 200~400 KB。 |
| **文件名限制 (Naming)** | 仅支持字母、数字、下划线、短横线与空格，**长度 ≤ 30 字符** | 严禁中文字符、特殊符号（如 `@#$%^&*`），否则车机或 App 会报错。 |
| **U 盘目录层级** | 必须存放于 U 盘根目录下的 **`Wraps/`** 文件夹 | U 盘格式需为 FAT32 或 exFAT。例如 `E:\Wraps\Marvel_White.png`。单个 U 盘最多读取 10 款。 |
| **手机 App 导入** | Tesla App（版本 ≥ v4.59.0） | 路径：**Creations** → **Wrap** → **Upload** 上传。App 限制最多保存 10 款。 |
| **车机生效步骤** | 车机中控大屏启用 | 路径：**玩具箱 (Toybox)** → **个性化车漆 (Paint Shop)** → **Wraps 标签页** 选取即可实时 3D 渲染。 |

---

## 二、 三维 UV 空间几何映射与朝向旋转法则 (UV Mapping & Rotation Logic)

特斯拉车机使用的是 3D 模型展开的 UV 贴图。虽然贴图在平面上是一张二维正方形，但不同区域映射到三维车体曲面时具有截然不同的法线方向。**若不校正旋转方向，角色贴上车门后会变成“趴着”或“倒立”**。

```
                  前车头 (Front / -Y)
                  +-------------------+
                  |      前保险杠     |
                  +-------------------+
                  |      前机盖       |  <-- 0° 正立（无需旋转）
                  |     (Hood)        |
+-----------------+-------------------+-----------------+
|  左侧车身立面   |      A 柱流线     |  右侧车身立面   |
| (Driver Side)   |                   |(Passenger Side) |
| 车顶在 +X (右)  |     全景天幕玻璃  | 车顶在 -X (左)  |
| 地面在 -X (左)  |      (Glass)      | 地面在 +X (右)  |
|                 |                   |                 |
| 需顺时针旋转 90°|      C 柱流线     | 需逆时针旋转 90°|
| (rotate -90°)   |                   | (rotate 90°)    |
+-----------------+-------------------+-----------------+
                  |      后行李箱     |  <-- 0° 正立（无需旋转）
                  |     (Trunk)       |
                  +-------------------+
                  后车尾 (Rear / +Y)
```

### 1. 各区域精确旋转与朝向数学公式

1. **前机盖（Front Hood, y ≈ 140~380, x ≈ 370~654）**：
   - 朝向特性：水平俯视面，车头向上（-Y），挡风玻璃向下（+Y）。
   - **旋转规则**：**保持 0° 正立**，无需任何旋转。
2. **左侧车身与车门（Driver Side, x ≈ 30~220, y ≈ 260~680）**：
   - 朝向特性：垂直立面。车顶朝向 UV 的 `+X` 轴（向右），地面朝向 `-X` 轴（向左）。
   - **旋转规则**：必须执行 **顺时针 90° 旋转**（在 Python PIL 中为 `img.rotate(-90, expand=True)`）。
   - **朝向自检**：旋转后，角色的**头部朝向右侧（+X），双脚朝向左侧（-X）**。贴到车机 3D 模型上时，角色设计为垂直正立（待实车3D预览最终复核）。
3. **右侧车身与车门（Passenger Side, x ≈ 804~994, y ≈ 260~680）**：
   - 朝向特性：垂直立面。车顶朝向 UV 的 `-X` 轴（向左），地面朝向 `+X` 轴（向右）。
   - **旋转规则**：必须执行 **逆时针 90° 旋转**（在 Python PIL 中为 `img.rotate(90, expand=True)`）。
   - **朝向自检**：旋转后，角色的**头部朝向左侧（-X），双脚朝向右侧（+X）**。贴到车机 3D 模型上时，角色设计为垂直正立（待实车3D预览最终复核）。
4. **后行李箱与车尾（Trunk / Rear, y ≈ 880~995, x ≈ 340~684）**：
   - 朝向特性：车尾后视立面，后挡风玻璃朝向（-Y），后包围朝向（+Y）。
   - **旋转规则**：**保持 0° 正立**，横向排列角色序列。

---

## 三、 痛车涂装美学体系：为什么二次元扁平画风是正解？(Aesthetics & Art Style)

车机屏幕与手机 App 中的 3D 车辆模型尺寸非常小（通常在 300~600px 视窗内）。**在微缩 3D 渲染环境下，平面设计的规律完全改变**：

### 1. 灾难模式 vs 成功模式对比复盘

| 维度 | ❌ 灾难模式（程序员机械拼贴） |  成功模式（高水准动漫痛车，如蜡笔小新范式） |
| :--- | :--- | :--- |
| **画风选择** | 混合使用真人剧照、3D CG 厚涂、不同来源的抠图。光影、线稿各不相同，杂乱冲突。 | **纯正二次元/扁平线稿漫画风（Cel-shaded + 明确黑勾线）**。线条洗练、纯色块面，无论缩放多小都清晰可读。 |
| **留白与流线** | 局部死板留白导致“空荡荡”，或粗暴堆砌大面积网点爆炸字变成“大油斑”。各门板孤立割裂。 | **高级流线贯穿（A/C柱拉花）＋ 呼吸感**。顺应车身曲面，由前挡、A 柱、车顶拱线、C 柱贯穿连成一体，浑然天成。 |
| **角色体量** | 机械填格子导致人物偏小（如 80~110px 邮票感），或车尾缩成 20px 辨认不清的杂点。 | **饱满视觉张力**。门板角色放大至 145~152px（覆盖 85% 立面高度）；车尾精选 5~6 核心角色，单人 55~65px 且具上下导轨画廊框架。 |
| **点缀手法** | 笨重的几何色块、粗线条导轨、巨大的广告牌 Logo。 | **轻盈微型装饰点缀**。仅使用 6~10px 的纤小星芒（✦）、微型光点，以及 1~1.5px 极细腰线拉花。 |

---

## 四、 全车布局构图与黄金配比原则 (Composition Layout SOP)

各区域设计推荐遵循以下黄金比例配比：

### 1. 车机盖与前挡基座（Front Hood & Cowl）
- **机盖核心原则**：**单核心视觉焦点，极度克制，留白率 ≥ 60%**。
- **角色大小**：最大宽度约 190~215px，置于重心 cy ≈ 270 处。
- **顶部徽章**：精致扁平 IP 胶囊徽章（高 24~28px）。
- **前挡基座（Cowl，y ≈ 340~358）**：三色空气动力学细饰条 + 微型标语/徽标，平滑过渡机盖与前风挡，杜绝断层空旷感。

### 2. 车门区域（4 Side Doors —— 饱满张力）
- **核心原则**：**每扇门 2 个角色，高低错落、动态呼应，占门板高度 80%~85%**。
- **角色大小**：门板有效高度（UV 的 X 跨度）约 165px，角色缩放至 **145~152px** 黄金尺寸，视觉饱满突出。
- **排布节奏**：前门与后门各 2 角色，采用高位前冲与低位施法的动态错落组合，避免呆板水平对齐。
- **侧裙与连接线**：车门下底裙贯穿 2px 极细双色饰线，B 柱门缝嵌入 20px 微标。

### 3. 前后挡两侧流线拉花（A-Pillars & C-Pillars）
- **A 柱区域（y ≈ 170~350, x ≈ 250~320 / 706~770）**：
  - 顺应 A 柱三维曲率绘制 3px 主题色动感拉花 + 双拼副线。
  - 点缀 4 颗 6px 金色星芒（✦）与底角 16px 微型徽标，衔接机盖与全景玻璃。
- **C 柱区域（y ≈ 690~845, x ≈ 255~325 / 700~770）**：
  - 顺应车尾收拢肩线绘制对应动感拉花，点缀星芒与角窗徽标。
- **车顶边轨（Roof Rails）**：1.5px 极细双拼饰线连接 A 柱与 C 柱，确保实车正侧视角呈现完整穹顶流线。

### 4. 车尾后部（Trunk / Rear —— 深度纵深画廊）
- **核心原则**：**精炼核心阵容，放大角色面积，构建饱满纵深画廊**。
- **英雄阵容**：精简至 **5~6 位标志性核心角色**。
- **角色尺寸**：单角色尺寸放大至 **55~65 像素**，纵向高度占比提升至 35% 以上。
- **框架体系（覆盖 y ≈ 880~995 纵深）**：
  - 顶部居中配置 80~90px 品牌/IP 胶囊铭牌；
  - 上下配置双层炭黑+主题色贯穿导轨；
  - 底部配置精致居中副标（如 `✦ AVENGERS ASSEMBLE ✦`）。

---

## 五、 自动化程序合成流水线模板 (Automation Code Pipeline)

以下为标准 Python 自动化合成模板，其他智能体或后续主题可直接套用：

```python
import os
from PIL import Image, ImageDraw, ImageFont

def build_tesla_wrap(template_path, assets_dict, output_path):
    tpl = Image.open(template_path).convert('RGBA')
    tpl_w, tpl_h = tpl.size
    tpl_alpha = tpl.split()[-1]

    canvas = Image.new('RGBA', (tpl_w, tpl_h), (255, 255, 255, 255))
    art_layer = Image.new('RGBA', (tpl_w, tpl_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(art_layer)

    def place(target, img, cx, cy, max_w, max_h, rotate_deg=0):
        if img is None: return
        im = img.copy()
        im.thumbnail((max_w, max_h), Image.Resampling.LANCZOS)
        if rotate_deg != 0:
            im = im.rotate(rotate_deg, expand=True, resample=Image.Resampling.BICUBIC)
        w, h = im.size
        target.alpha_composite(im, (int(cx - w // 2), int(cy - h // 2)))

    # 1. 前机盖 (0° 正立, 195x215)
    place(art_layer, assets_dict['hood_main'], cx=512, cy=270, max_w=195, max_h=215)

    # 2. 前挡基座与 A 柱流线 (A-Pillars)
    # 绘制顺应 A 柱曲面的拉花线条与微型星芒

    # 3. 后挡两侧 C 柱流线 (C-Pillars)
    # 绘制顺应 C 柱肩线的收拢拉花与角窗徽章

    # 4. 左侧车门 (必须 rotate -90°, 放大至 145~152px)
    place(art_layer, assets_dict['left_front_1'], cx=122, cy=350, max_w=148, max_h=152, rotate_deg=-90)
    place(art_layer, assets_dict['left_front_2'], cx=100, cy=435, max_w=138, max_h=142, rotate_deg=-90)
    place(art_layer, assets_dict['left_rear_1'], cx=122, cy=535, max_w=148, max_h=152, rotate_deg=-90)
    place(art_layer, assets_dict['left_rear_2'], cx=100, cy=615, max_w=142, max_h=146, rotate_deg=-90)

    # 5. 右侧车门 (必须 rotate +90°, 放大至 145~152px)
    place(art_layer, assets_dict['right_front_1'], cx=902, cy=350, max_w=148, max_h=152, rotate_deg=90)
    place(art_layer, assets_dict['right_front_2'], cx=924, cy=435, max_w=138, max_h=142, rotate_deg=90)
    place(art_layer, assets_dict['right_rear_1'], cx=902, cy=535, max_w=148, max_h=152, rotate_deg=90)
    place(art_layer, assets_dict['right_rear_2'], cx=924, cy=615, max_w=142, max_h=146, rotate_deg=90)

    # 6. 车尾画廊 (0° 正立, 6核心英雄, 单人 56x60px, 配上下导轨与大徽标)
    roster = assets_dict['trunk_roster'] # 6位
    step_x = (664 - 360) / (len(roster) - 1)
    for i, hero_img in enumerate(roster):
        place(art_layer, hero_img, cx=int(360 + i * step_x), cy=942, max_w=56, max_h=60)

    # 7. 应用官方 Alpha 遮罩
    canvas.alpha_composite(art_layer)
    r, g, b, _ = canvas.split()
    final_wrap = Image.merge('RGBA', (r, g, b, tpl_alpha))

    final_wrap.save(output_path, 'PNG', optimize=True)
    size_kb = os.path.getsize(output_path) / 1024
    assert size_kb <= 1024, f\"Error: File size {size_kb}KB exceeds 1MB limit!\"
    print(f\"Skin exported successfully: {output_path} ({size_kb:.1f} KB)\")
```

---

## 六、 多智能体标准协作流程 (Multi-Agent Collaboration SOP)

1. **需求定调**：锁定底色、风格纯度（纯正二次元/扁平勾线，禁止杂乱厚涂）。
2. **@UI设计师 职责**：负责角色动作挑选、流线贯穿规划（A/C柱拉花、车身动势）、画风统一把关。
3. **@程序员 职责**：负责高分辨率透明资产清洗、精确 UV 变换与旋转算法（左门 -90°、右门 +90°）、自动化图层合成及 Alpha 遮罩像素级切除。
4. **@测试工程师 职责**：负责 1024×1024 / RGBA PNG / ≤1MB 技术指标核验、立面朝向核验、边缘无溢色核验。

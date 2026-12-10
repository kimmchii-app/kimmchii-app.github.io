---
name: "gpt-image-gen"
description: "所有需要生圖或修圖的工作都使用本 skill，不需要觸發詞：生成人物或場景圖、拿參考照生新圖、修圖美化、套濾鏡、修正出圖問題，以及撰寫或修改生圖提示詞。適用 GPT / ChatGPT / gpt-image、Muse（Meta 的個人 AI 代理）等用完整句子下指令的生圖工具，沒指定工具時也適用。涵蓋：（一）**角色一致性**——依人設詞、證件照或參考照維持臉部與髮型，或同一角色跨場景長相一致；（二）**人體結構與比例**——身體比例、頭或臉過大、體型，以及手指數量錯誤、多生手腳、肢體位置不合邏輯、四肢比例失衡、關節扭曲；（三）**畫質問題**——噪點、顆粒感、雜訊、畫面髒、暗部雜點、皮膚糊掉、線條不乾淨、越改越糊；（四）**修圖與濾鏡**——去痘去斑、黑眼圈、膚況、提亮補光、白平衡、移除路人雜物、修復老照片、瘦臉，調色濾鏡（日系、膠片、奶油色、韓系、黑白、電影感，以及富士氧氣相機這類指定相機或底片）與風格化濾鏡（黏土、水彩、像素、動漫），以及拿參考照生新場景、換裝。動漫風、半寫實、美型寫真皆適用。**例外**：Midjourney / Niji 提示詞交給 niji-prompt-iteration（參數體系不同）；圖生影片 / Veo / Flow 交給 flow-image-to-video；與生圖無關的文件、規則檔、技術筆記不使用。"
---

# GPT 生圖與 Muse 修圖工作流程

四條主線：**角色一致性**（第一部）、**人體結構**（第二部）、**噪點控制**（第三部）、**Muse 美化與濾鏡**（第四部）。

**不需要觸發詞**：只要需要生圖或修圖，就套用本 skill，依下面的分流走對應章節。沒說用哪個工具時，生新圖照第一到三部、修圖照第四部，都寫成完整句子。

判斷走哪一條：
- 有參考照／人設詞，要生人物 → 第一部
- 要調體型、或回報手腳崩壞 → 第二部
- 貼出結果回報畫質問題 → 第三部
- 生一張完整人物圖 → 第一部產出臉，第二部產出身體，第三部的基底句收尾
- 用 Muse 美化現有照片、套濾鏡 → 第四部（工作方式與前三部不同，不混用）
- 用 Muse 拿參考照生新場景、換裝 → 第四部「用參考照生新圖」
- 用 Muse 從零生人物圖（沒有參考照）→ 第一到三部照用，寫成完整句子；半身構圖用第二部的半身 BODY LOCK
- 沒有人物的圖（風景、物品）→ 第三部的畫質原則；要調色就用第四部的濾鏡

前三部的產出是**可以疊加的區塊**，不是三選一。

---

# 第一部：角色一致性

## 核心原理

GPT 沒有臉部特徵嵌入機制。上傳參考照時，模型是「看過一眼憑印象重畫」，不是在對齊特徵點。而且**文字條件的權重遠高於圖片條件**——提示詞裡一句 `handsome young man` 就足以把參考照的臉洗掉，換成模型自己的帥哥模板。

所以有效做法是**把臉寫死**：證件照提供整體印象，文字描述提供可驗證的約束。兩者缺一，一致性都會崩。

這也是「我明明給了照片為什麼不像」的答案——提示詞其他部分在跟照片打架。

## 步驟 1：讀圖，逐項抽取特徵

看參考照，把臉拆成可用文字描述的項目。**不要寫「好看的眼睛」這種主觀詞**，要寫形狀、比例、顏色。

| 項目 | 抽什麼 |
|---|---|
| 臉型 | 輪廓（鵝蛋/方/尖）、下顎線銳利度、顴骨高低 |
| 眼睛 | 眼型、眼尾上揚或下垂、雙眼皮/內雙/單眼皮、瞳色、眼距 |
| 眉毛 | 粗細、形狀、眉峰位置、顏色 |
| 鼻 | 鼻梁高度、鼻頭形狀、鼻翼寬窄 |
| 嘴 | 唇厚、唇形、靜止時嘴角走向、唇色 |
| 特徵記號 | 痣、雀斑、疤、酒窩——**連位置一起寫** |
| 髮 | 髮色（含髮根色差、挑染）、長度、分線方向、髮質、瀏海形狀 |
| 膚 | 膚色明度、冷暖調 |

特徵記號最值得投資。痣和雀斑是 GPT 少數會穩定復現的元素——因為它是離散、可驗證的，不像「鵝蛋臉」那樣有詮釋空間。一顆位置明確的痣，幫助往往大於三句臉型描述。

## 步驟 2：組出 IDENTITY LOCK

固定格式產出，**之後每次出圖原封不動貼上**，一個字都不要改。每次重寫描述，臉就會漂一次。

```
[IDENTITY LOCK — match the uploaded reference photo exactly]
Face: <臉型>, <下顎線>, <顴骨>
Eyes: <眼型>, <眼尾走向>, <眼皮>, <瞳色>
Brows: <粗細>, <形狀>, <顏色>
Nose: <鼻梁>, <鼻頭>
Mouth: <唇厚>, <唇形>, <靜止嘴角走向>
Marks: <記號與位置>
Hair: <髮色>, <長度>, <分線>, <髮質>, <瀏海>
Skin: <膚色調>

Preserve the exact facial proportions, features and hairstyle
from the reference photo. Do not idealize, beautify, restyle,
or substitute a generic attractive face.
```

最後兩句是防護句，**不能省**。`Do not idealize` 專門壓制模型把臉往自家模板拉的傾向。

## 步驟 3：檢查衝突

**主觀外貌形容詞**——`handsome`、`beautiful`、`gorgeous`、`perfect face`、`flawless`。這些是模型模板的呼叫詞，會直接覆蓋參考照。一律刪除。使用者若要「好看」，靠打光和構圖達成。

**重複描述打架**——場景段又寫了一次髮色或瞳色且與 LOCK 不一致。刪場景段那句，以 LOCK 為準。

**風格詞會改寫臉**——要換畫風但保臉，寫法要限縮風格作用範圍：
```
rendered in anime illustration style, but keep the facial
structure, proportions and features identical to the reference photo
```

## 跨場景維持一致

1. IDENTITY LOCK **逐字複製**，不要「順手優化措辭」。
2. 參考照**每次重新上傳**，模型不記得上一輪。
3. 只改場景、動作、服裝段。
4. 角度控制在正面到四分之三側臉。全側臉和大俯仰角會大幅掉相似度——參考照是正面，模型缺該角度資訊只能腦補。

## 界線

- **相似度到不了「同一個人」**。能做到「明顯是同一個角色設定」，做不到證件照等級還原。
- **畫風跨度與相似度成反比**。寫實照 → 動漫風，五官必然重新詮釋，能保住的只有髮型、髮色、瞳色、記號這類可描述特徵，臉部骨架保不住。
- **多人同框一致性下降**。人越多每張臉分到的注意力越少，超過兩人建議分開生成再合成。

---

# 第二部：人體結構與比例

## 核心原理

多生一隻手臂、手指數量錯誤，**通常不是模型「算錯」，是提示詞留了空白**。沒交代左手在哪，模型就自己補一個；沒說清楚手在做什麼，它就畫一團模糊的東西然後多長兩根指頭。

而且 GPT 幾乎不吃 negative prompt。寫 `no extra fingers`、`correct anatomy` 大多無效，偶爾還會因為把注意力引到「手指」而更糟。**策略不是禁止錯誤，是消滅錯誤發生的空間。**

三個手段：明確交代每一肢、降低肢體重疊、必要時把高風險部位移出畫面。

## 體型校準階梯

`muscular` 在 GPT 上會直接跳到健美選手。要「健壯但正常」需要精準用詞：

| 中文 | 英文 | 效果 |
|---|---|---|
| 纖細 | `slender, slim build` | 動漫預設值，容易變紙片人 |
| 精瘦有線條 | `lean, defined muscle tone` | 看得到腹肌但不厚實 |
| **健壯勻稱** | **`athletic build, well-proportioned, solid frame`** | **多數人要的區間** |
| 厚實寬肩 | `muscular, broad-shouldered, thick torso` | 明顯壯碩 |
| 健美 | `heavily muscled, bodybuilder physique` | 通常不是想要的 |

想要健壯又不誇張，用 `athletic build` 打底，再加 `broad shoulders`、`solid chest` 這類**部位限定**的加強，比整體拉高 `muscular` 等級可控得多。

## BODY LOCK 區塊

與 IDENTITY LOCK 分開，同樣可跨圖重複使用：

```
[BODY LOCK]
Build: athletic, well-proportioned, solid natural frame
Proportion: 7.5 to 8 head-heights tall, realistic human anatomy
Shoulders: broad, clearly wider than waist
Limbs: arms and legs proportional to torso, natural length
Hands: five fingers on each hand, both hands fully accounted for
Joints: elbows, wrists, knees bend in anatomically correct directions
```

**頭身比是最有效的單一槓桿。** `7.5 head-heights` 是美術標準寫實比例，`8 heads` 是理想化英雄比例，動漫風可到 `8.5`。明確寫出數字能同時防止兩種常見崩壞：頭太小配長腿（動漫風預設傾向）、以及四肢過長像麵條。

`Limbs: proportional to torso` 看似廢話但有用——GPT 最常見的比例錯誤就是手臂比身體長。

## 半身構圖：寫頭身比沒有用

`7.5 head-heights` 只有全身入鏡時模型才對得起來。腰部以上的半身圖看不到腿，模型沒辦法照頭身比畫，頭會照它自己的習慣變大，常見結果是 6 頭身左右的大頭比例。

半身構圖要改寫**畫面裡看得到的比例**：

```
[BODY LOCK — waist-up]
Proportion: realistic adult proportions, head small relative to the shoulders
Shoulders: about 1.75 head-heights wide, about three face-widths
Neck: clearly visible, about a third of a head long
Face: eye line at the middle of the head
Framing: waist-up, the head takes up about a quarter of the image height
```

這些數字出圖後可以直接量：頭頂到下巴當 1 頭，肩寬不到 1.6 頭，或頭超過畫面高度的三分之一，就是頭太大，重生。

會讓頭**看起來**更大的造型，使用者沒有指定時避開：

- 高領、立領把脖子藏起來，頭像直接放在肩膀上
- 蓬鬆長髮從兩側蓋住肩膀，頭的輪廓被撐寬，肩寬被吃掉
- 構圖太近：特寫、胸口以上，臉變成畫面主角

沒有指定造型時，優先選露出脖子和鎖骨的領口，頭髮至少讓一邊肩膀露出來。

## 手的策略：藏 > 簡化 > 明寫

依可靠度排序，優先用上面的：

**一、移出畫面或自然遮蔽**
最可靠。手插口袋、背在身後、半身構圖裁在胸口以上。若使用者對手沒有特別需求，直接這樣處理。
```
hands in pockets / hands behind back /
portrait cropped at chest level, hands out of frame
```

**二、簡化手的動作**
握住一個**大而簡單**的物件（馬克杯、書、粗握把），比空手張開或握細長物件安全得多。細長物件（刀、筆、香菸）失敗率最高，手指要精確包覆。
```
one hand resting flat on the table, the other holding a mug
```

**三、明確描述兩隻手**
非露手不可時，**兩隻手都要交代**，即使其中一隻只是垂著。空白就是模型的創作空間。
```
right hand raised near the temple, fingers loosely curled;
left hand resting palm-down on the thigh, fingers relaxed and together
```
`fingers together` 比 `fingers spread` 安全——併攏的手指模型不用逐根畫，張開的要畫五次就有五次出錯機會。

## 姿勢寫成物理鏈

肢體位置不合邏輯，是因為提示詞只給了結果沒給路徑。把每一肢從近端關節往遠端寫，模型才有辦法接得起來。

不要寫：
```
lying back casually, one hand near his head
```

改寫成：
```
reclining against the wall, torso angled slightly toward the viewer;
right upper arm raised, elbow bent about 90 degrees pointing outward,
forearm angled back so the hand rests beside the temple;
left arm extended down along the side, resting on the hip
```

肩 → 肘 → 腕 → 手，每一段給方向與角度。寫起來囉唆，但這是唯一能讓 GPT 把關節接對的方法。

## 高風險構圖

這些情況失敗率顯著偏高，**事前告知使用者**，讓他知道可能要多生幾次，或考慮換構圖：

- **斜躺 / 半躺姿勢**——前縮透視加肢體重疊，最容易生出多餘手臂
- **手持細長物件**（刀、槍、筆、菸）——手指包覆最難
- **手靠近臉或頭髮**——兩個高細節區重疊，模型容易混淆邊界
- **雙臂交叉、雙手交握**——重疊處最常多長手指
- **坐姿且大腿朝向鏡頭**——腿部前縮，容易比例崩
- **多人肢體接觸**——擁抱、牽手、搭肩，失敗率最高

若構圖同時命中兩項以上（例如斜躺＋持刀），直接說明這是高難度組合，建議分開驗證：先生一張姿勢對的，確認後再加物件。

## 修正已崩壞的圖

發現手指多了、手臂多了時，**不要用局部 edit 修**。GPT 的 edit 會重新編碼全圖，修手的同時臉會漂、噪點會累積（見第三部成因 D），常常越修越糟。

1. 保留原提示詞。
2. 針對崩壞部位補上明確描述——手崩就補完整的兩手交代，肢體位置怪就補物理鏈。
3. 整張重生。

重生比修圖便宜，也比較不會連帶破壞已經對的部分。

## 界線

- **無法保證零錯誤**。手部崩壞在 gpt-image 上是機率問題，好的提示詞把失敗率從七成壓到兩三成，不會到零。預期要生幾次。
- **negative prompt 不可靠**。`no extra limbs`、`anatomically correct` 效果微弱，不要當主要手段。
- **極端體型難達成**。過度壯碩或過瘦都會往模型平均值回歸，要靠反覆生成挑選。

---

# 第三部：噪點控制

噪點有五種成因，長得很像但處方完全不同。同一段去噪詞對 A 有效、對 B 無效、對 C 還會殺掉想要的質感。

**先看噪點在哪 → 判斷成因 → 只針對該成因下處方。** 不要一開始就丟一大串通用詞。

## 診斷

| 噪點位置 | 成因 | 章節 |
|---|---|---|
| 只在暗部/陰影/黑背景，彩色細點 | 低光量化雜訊 | A |
| 均勻鋪滿整張，亮部也有，像覆一層砂 | 質感詞污染 | B |
| 大面積平坦區（皮膚、牆、天空）有蠕動微紋理 | 平坦區填充 | C |
| 邊緣毛躁、線條斷裂、越改越糊 | 連續編輯累積 | D |
| 局部風格不一致、像兩張圖拼起來 | 風格指令衝突 | E |

多重成因很常見，逐一處理。

沒有圖時一次問完三題：這張是重生的還是接著改的（→D）／畫面整體偏暗嗎（→A）／提示詞有沒有畫材、底片、年代感的字（→B）。

## 成因 A：低光量化雜訊

最常見也最常被誤診。暗部有效位元少，量化誤差顯現為彩色細點。**叫模型「不要有噪點」無效**——要給暗部一個光源。

不要寫：
```
dark industrial background, pitch black surroundings, low key lighting
```

改寫成：
```
dim industrial machinery lit by soft green-amber ambient glow,
shadows lifted with gentle fill light,
deep but readable blacks, no crushed shadows
```

`dark` 是叫模型把數值壓到底；`dimly lit by X` 是叫它畫一個微弱光源。後者暗部落在安全區間。

補強（置於尾段）：`clean shadow rendering, smooth tonal falloff in dark areas`

若畫面**必須**是高反差暗調——這是風格選擇，不該勸退——告知只能改善不能根治，殘留雜訊走後製降噪，通常比犧牲氛圍划算。

## 成因 B：質感詞污染

模型把這些詞理解為「加入高頻紋理」。**唯一能靠刪字根治**的成因，優先檢查。

| 移除 | 為什麼 | 真要這感覺時改用 |
|---|---|---|
| `oil painting` / `impasto` / `visible brushstrokes` | 直接生成筆觸紋理 | `smooth painterly rendering, blended edges` |
| `film grain` / `35mm` / `analog photo` | 明示要底片顆粒 | `cinematic color grading, filmic contrast` |
| `vintage` / `retro` / `aged` / `weathered` | 年代感＝劣化紋理 | `muted desaturated palette, warm faded tones` |
| `gritty` / `grimy` / `grunge` | 髒感＝噪點 | `worn surfaces, subtle dirt on objects only` |
| `textured` / `canvas texture` / `paper texture` | 直接鋪材質 | 刪掉，不要替代 |
| `hyperdetailed` / `intricate` / `ultra detailed` | 沒指定對象，細節塞滿平坦區 | `sharp focus on face and hands`——指名要哪裡細 |

最後一列值得說明：這類詞沒有作用對象，模型只好到處加細節，平坦區就變噪點。

## 成因 C：平坦區填充

大面積低對比區出現細微蠕動紋理。模型傾向避免完全平坦的色塊。

```
clean digital illustration, smooth airbrushed shading,
even color gradients, flat clean color fields
```

寫實人像另加 `smooth clean skin rendering, soft subsurface glow`。

否定式（`without excessive pore texture`）效果不穩，**只能搭配正面敘述**，不可單獨用。

## 成因 D：連續編輯累積

每次 edit 都是完整重新編碼，壓縮痕跡逐輪疊加。改到第三四輪必然劣化，**此時加任何去噪詞都沒用**。

1. 回到最初提示詞，把所有修正**一次整合**，重新生成。
2. 不要用「在這張圖上把 X 改成 Y」連續疊加。
3. 某輪構圖好但有噪點，留下該輪提示詞重生，不要續改。

判斷：問「這張是第幾次改的？」超過兩輪就高度懷疑。

說明時要講清楚**為什麼**要重來——否則重生感覺像走回頭路，使用者會抗拒。

## 成因 E：風格指令衝突

提示詞同時要求互斥渲染方式，模型在兩者間插值，局部糊掉。

常見衝突：`anime style` + `photorealistic`／`cel shaded` + `volumetric lighting`／`flat illustration` + `ultra realistic textures`／`watercolor` + `sharp crisp details`。

請使用者**選一邊**，再用該風格內部的詞補足。例如動漫臉配寫實光影：
```
anime illustration with realistic lighting and rendering,
soft cinematic light, detailed shading, anime facial structure
```
把「寫實」限縮到光影，而非整體渲染。

## 分風格畫質基底句

**不要三組混用**——混用本身就觸發成因 E。

**動漫／插畫：**
```
clean anime illustration, smooth cel shading,
crisp clean linework, flat even color fields, sharp clean edges
```

**半寫實／美型插畫：**
```
polished semi-realistic digital painting,
smooth blended shading, clean soft edges, even skin tones
```

**寫真／寫實人像：**
```
clean high-resolution photographic rendering,
smooth natural skin, soft even studio lighting, high clarity
```

## 界線

- **高反差暗調風格**的暗部雜訊：只能改善，無法根治。
- **已改四五輪**的圖：不重生就救不回來。
- **模型固有解碼紋理**：100% 檢視下永遠看得到一點。用途若是印刷或大圖輸出，走後製降噪或外部放大。

---

# 完整提示詞結構

生一張完整人物圖時，依序組裝：

```
[IDENTITY LOCK 區塊]        ← 第一部
[BODY LOCK 區塊]            ← 第二部
[風格基底句]                ← 第三部，三選一
[場景 / 光線]
[姿勢物理鏈 + 兩手交代]     ← 第二部
[服裝]
[鏡頭 / 景別]
```

兩個 LOCK 放最前面。後面的 token 有機會覆寫前面的設定，把身分與結構約束放最前能拿到最完整的條件權重。

半身構圖時，BODY LOCK 換成第二部的半身版。在 Muse 上用時，把整段改寫成完整句子。

---

# 第四部：Muse 圖片美化與濾鏡

用 Muse 美化照片、套濾鏡、拿參考照生新圖時走這一部。這裡的 Muse 是 Meta 的個人 AI 代理（Muse App、muse.ai、WhatsApp 裡都能用），不是 Meta AI App：像傳訊息給人一樣交代工作，修圖用什麼方法由它自己決定。

前三部是「描述一張新圖」，這一部主要是「交代一件修圖工作」。**修圖時前三部的寫法不要直接搬過來**；要生新圖時（用參考照，或從零生人物）才借用第一、二部的原則。

## 和 GPT 哪裡不一樣

| | GPT（前三部） | Muse |
|---|---|---|
| 編輯 | 每次 edit 重算整張，越改越糊 → 偏好整張重生 | 設計上只改點名的部分、其餘保留，可以在同一個對話接著改 |
| 寫法 | 關鍵字區塊、LOCK 區塊 | 口語的任務指令：改什麼＋保留什麼。模型會先推理規劃再動手 |
| 後續輪次 | 重貼完整提示詞 | **只講這一輪的改動**，不重寫整段 |
| 指定位置 | 只能靠文字 | 主要靠文字（畫面方向＋參照物）；Meta AI App 另有標註工具 |
| 風格 | 形容詞堆疊 | 直接點名媒材或風格，比形容詞準 |

## 核心原理

**一、改動要點名，保留也要點名。** Muse 只動你指定的地方，但沒說要保留的就不在保護範圍內。每一輪都附一句保留清單。

**二、一輪只做一件事。** 去瑕疵＋提亮＋調色寫在同一句，模型會一起重算，臉最容易跟著漂。拆開，一輪一件，確認了再往下。

**三、不要說「變漂亮」。** 跟第一部同一個原理：`beautiful`、`prettier`、`more attractive`、`beautify`、`flawless` 是模板臉的呼叫詞，修完會變另一個人。美化要寫成**具體的修圖動作**（去掉左臉頰那顆痘、淡化黑眼圈），不寫結果的形容詞。

## Muse 是代理，不是修圖 App

- **圖要跟指令一起送。** 指令寫 `this image` 卻沒附圖，Muse 只會回頭要圖。先附照片再送出；漏附的話直接補傳照片，它會接著做，不用重貼指令。
- **它會停下來確認。** 缺東西或需要你點頭時，Muse 會先回來問，任務紀錄會記下它問了什麼。回覆它才會繼續。
- **可以要它用程式調色**（待驗證）。Muse 在自己的虛擬電腦上工作，調色濾鏡可以試著要它用影像處理工具調曲線和色彩平衡，而不是重新生成。做得到的話，臉和細節完全不會動，等於真正的濾鏡。在調色指令最後加：

```
Do this as a color adjustment with image-processing tools
(curves, color balance, saturation), not by regenerating the image,
so every detail stays pixel-identical.
```

- **可以請它記住常用濾鏡**（待驗證）。Muse 會記住使用者在意的事，可以請它把一組配方記成一個名字（例如「氧氣濾鏡」），之後附圖說名字就好。

## 工作順序

上傳原檔，不要用截圖或被通訊軟體壓縮過的版本——Muse 會保留沒點名的部分，輸入的壓縮痕跡也會一起被保留下來。

完整美化依這個順序，一步一輪：

1. **清理**：移除路人、雜物，修復破損 → 先定構圖
2. **光線**：曝光、暗部、白平衡、補光
3. **人像修飾**：瑕疵、黑眼圈、膚況、輪廓
4. **濾鏡**：最後套

濾鏡放最後：它會改變膚色和明暗，先套再修，等於在偏色的基準上修臉，後面的輪次也可能把色調帶走。只要套濾鏡時直接跳第 4 步。

要的效果剛好是 Meta AI App 的 presets（老照片修復、換髮型、黏土人、16-bit…）或 IG 限動的 AI 效果，也可以直接去那邊一鍵套，不必寫提示詞。

## 每輪模板

```
Edit this image: <這一輪唯一的改動，寫出部位與程度>.
Keep everything else exactly the same — the face, facial features,
expression, hairstyle, pose, clothing, background and colors.
Natural, subtle result.
```

- 這一輪要改的東西，從保留清單裡拿掉（調色那輪拿掉 colors，換背景那輪拿掉 background）。
- 非人像（風景、食物、商品）把清單換成畫面裡的主要物件與構圖。
- 最後一句控制強度；要明顯一點換成 `clearly visible but still natural`。

清理與光線常用句：

| 要做的 | 寫法 |
|---|---|
| 移除路人 | `Remove the person in the background on the right and fill the area to match the surroundings.` |
| 修復老照片 | `Restore this old photo: repair the scratches and tears, recover the faded color, keep the faces and expressions exactly as they are.` |
| 偏黃偏藍 | `Correct the yellow color cast so the whites look neutral.` |
| 臉太暗 | `Lift the shadows on the face as if lit by a soft fill light from the front.` |

## 指定位置

Muse 裡主要靠文字指位置。寫**畫面方向＋參照物**，不要只寫「那顆」「那個人」：

```
the small blemish on the cheek on the left side of the image
the person in a red jacket in the background, right side of the image
```

左右用畫面方向寫（`left side of the image`），比 `her left` 不容易搞混。

在 Meta AI App 修圖時，圖片上有 markup 圖示可以直接圈：

```
Remove what I circled. Keep everything else unchanged.
```

一次只指一處或同一類東西。指很多處等於一輪做很多件事。

## 人像修飾

**強度階梯**——從輕往重選：

| 程度 | 寫法 | 風險 |
|---|---|---|
| 輕修 | `even out the skin tone slightly, keep the natural skin texture and pores` | 幾乎不漂 |
| **自然美顏** | **`soften the blemishes and under-eye shadows, keep the skin texture visible`** | **多數人要的區間** |
| 美顏 app 感 | `very smooth airbrushed skin with a soft glow` | 塑膠感，五官最容易被重畫 |

**常見動作：**

| 要做的 | 寫法 |
|---|---|
| 去痘、去斑 | `remove the small blemish on the cheek on the left side of the image`——寫位置 |
| 黑眼圈 | `lighten the dark circles under the eyes, keep the eye shape and lower lashes unchanged` |
| 泛紅不均 | `even out the redness on the cheeks and nose` |
| 眼睛有神 | `add a soft catchlight in both eyes`，不寫 `make the eyes prettier/bigger` |
| 牙齒 | `whiten the teeth slightly, a natural shade, not pure white` |
| 瘦臉、瘦脖子 | 指明部位＋`slightly slimmer`，一次一個部位 |
| 表情 | 寫肌肉動作：`lift the corners of the mouth very slightly`，不寫 `smile`、`gentle`——在其他編輯模型上這兩個字常被放大成大笑 |

**畫質提升**：不寫 `sharpen`、`HD`、`8k`、`ultra detailed`，容易修成邊緣過銳、皮膚像砂紙（第三部成因 B 同理）。寫目標狀態：

```
Make the image cleaner and clearer: reduce the noise in the shadows,
keep the soft natural focus and skin texture. Do not over-sharpen.
```

## 濾鏡

先分清楚是哪一種，寫法完全不同：

- **調色濾鏡**：只改顏色與明暗，內容不動（日系、膠片、奶油色、黑白…）
- **風格化濾鏡**：把圖重畫成另一種媒材（動漫、黏土、水彩、像素…），臉一定會被重新詮釋

### 調色濾鏡

```
Apply a <subtle / moderate / strong> <濾鏡名> color grade to this image:
<調色特徵>.
Change only color and tone — do not change the people, faces,
expressions, composition, objects or level of detail.
```

第三行是防護句，**不能省**。沒有它，「套濾鏡」可能被理解成「重拍一張這種風格的照片」，光影、臉、背景細節一起被改寫。

要臉和細節一點都不動，再加上「用程式調色」那段（見「Muse 是代理，不是修圖 App」）。

只丟濾鏡名不夠，每個人想像的「日系」都不一樣。要寫**看得到的特徵**：亮部、暗部偏什麼色、飽和度、對比、要不要顆粒。

| 濾鏡 | 調色特徵 |
|---|---|
| 日系空氣感 | `bright and airy, slightly overexposed, low contrast, soft lifted shadows with a faint cyan-green tint, gently desaturated` |
| 奶油／奶茶色 | `warm creamy beige tones, soft low contrast, muted saturation, slightly milky warm highlights` |
| 膠片暖調 | `warm analog film color, soft highlight roll-off, slightly faded blacks, subtle fine grain` |
| 韓系清透 | `clean bright whites, soft pastel tones, rosy natural skin tones, low contrast, slightly cool shadows` |
| 電影青橙 | `cinematic teal-and-orange grade, cool shadows, warm skin tones, moderate contrast` |
| 復古褪色 | `faded retro color, muted reds and yellows, lifted matte blacks, slight warm cast, no scratches or added texture` |
| 黑白 | `black and white conversion, rich midtones, deep but not crushed blacks, natural contrast` |
| 夢幻柔光 | `soft dreamy glow around the highlights, light haze, pastel tones, low contrast` |
| 暗調氛圍 | `moody low-key grade, deep but readable shadows, muted desaturated colors, warm highlights` |
| 富士氧氣相機 | 完整指令見下方「指定相機或底片」 |

- **顆粒**：要膠片色但不要顆粒，拿掉 `subtle fine grain` 改寫 `no added grain`。這裡顆粒是效果不是噪點，要不要先問。
- **復古**：`vintage`、`aged` 會被當成要加刮痕、劣化紋理（第三部成因 B），只描述顏色，並補 `no scratches or added texture`。
- **強度**：用 `subtle`／`moderate`／`strong`。百分比（`50% strength`）模型沒辦法精準執行，不要寫。
- **換濾鏡**：重新上傳**套濾鏡前**那張再套，不在已套過的圖上疊。兩層調色疊加，膚色會越偏越遠。

### 指定相機或底片

使用者點名某台相機或某款底片（富士氧氣相機、果凍相機、CCD、Portra…）時：

1. **先查清楚它裝什麼底片、出片長什麼樣**，不要憑名字猜。「氧氣」「果凍」這類是行銷名，本身不描述顏色。
2. **指令裡寫出底片或相機型號**，再補看得到的特徵。Muse 遇到不熟的東西會自己上網查。
3. **相機的打光特徵分開處理**：閃光燈直打、漏光、暗角是光線或畫面效果，不是調色，會被防護句擋掉。要的話另開一輪，放在工作順序第 2 步（光線），調色之前。

**富士氧氣相機**（FUJIFILM Oxygen Camera）：內裝 Fujicolor C200 底片的傻瓜底片機，固定光圈快門。晴天出片偏亮、對比低、膚色透亮，也就是所謂的「氧氣感」。App Store 上有同名的美顏 App「氧氣相機」，使用者沒說富士時先確認是哪一個。

```
Apply a moderate Fujicolor C200 film color grade to this image,
like a daylight snapshot from a point-and-shoot film camera:
bright and airy exposure, luminous slightly cool skin tones,
low contrast, soft lifted shadows with a cool cyan-green tint,
clear greens and blues, gently muted saturation,
very fine subtle grain.
Change only color and tone — do not change the people, faces,
expressions, composition, objects or level of detail.
```

閃光燈版（夜拍、室內派對感），先做這輪再套上面的調色：

```
Relight this image as if shot with the small built-in flash of a
point-and-shoot film camera: the subject lit flat from the front,
the background falling off darker behind them.
Keep the faces, expressions, pose and composition unchanged.
```

### 風格化濾鏡

```
Turn this image into a <媒材>.
Keep the same composition, pose, hairstyle, hair color,
clothing colors and background layout.
```

媒材要點名（`claymation figure`、`watercolor illustration`、`16-bit pixel art`、`anime illustration`），`cute style`、`artistic` 太模糊。

保得住的是髮型、髮色、服裝、配色、構圖，臉部骨架保不住（同第一部界線：畫風跨度與相似度成反比）。要看得出是本人，保留清單加上可描述的特徵——痣的位置、眼鏡、瀏海形狀——比 `keep the face` 有效。

## 用參考照生新圖

換衣服、換場景、換姿勢，或任何「拿照片當參考重新生成一張」的需求走這段。這不是修圖：臉一定會被重畫，「嚴格保留、不得換臉」只能盡量接近（同第一部界線）。

**拆兩輪：先生圖，再套色。**

1. 第 1 輪只生場景：人物、服裝、場景、光線、姿勢、鏡頭，不加濾鏡。臉不像就重生這一輪。
2. 第 2 輪在結果上套調色濾鏡，用「調色濾鏡」的模板和防護句，不重畫臉。

合在同一輪的話，臉不像時連濾鏡一起重來；濾鏡裡的柔化、霧化字眼也會把臉的細節柔掉。

**第 1 輪的寫法**（借用第一部、第二部的原則）：

- **臉要寫具體**：「保留五官」沒有約束力。寫臉型、眼型，痣和雀斑連位置一起寫，再加髮型髮色（第一部步驟 1）。
- **拿掉會把臉拉走的字**：
  - 年齡詞跟人設打架，例如寫了成年女性又寫「少女」，會把臉往年輕拉。統一用「她」。
  - 「韓系」「日系」這類地區美感詞是風格詞，可能把五官往那種美型拉。限縮成 `<風格> for the lighting and mood only, not for her face`。
  - `beautiful`、`flawless` 這類主觀詞一律刪（第一部步驟 3）。
- **柔化不要碰到臉**：柔焦、diffusion、bloom、glow、hazy、reduced microcontrast 疊在一起，臉的細節被柔掉，模型就會自己補一張臉。夢幻感留給前景、背景和光線，臉寫 `in clear, sharp focus`。
- **角度**：回眸、側身時寫 `face in three-quarter view, not full profile`（第一部）。
- **手**：兩隻手都要交代位置，手指併攏。雙手捧東西屬於手部重疊，想穩一點改成單手（第二部）。
- **半身構圖**：加上第二部的半身 BODY LOCK，不然頭容易畫大。
- **不要中英文重複描述同一件事**：兩段內容不完全一樣時，模型會想同時滿足，互相打架。

```
Create a new photo of the woman in the uploaded photo,
using her as the only person reference.

Her face must match the photo: the same face shape, eye shape,
eyebrows, nose, lips, moles and marks, and the same hairstyle
and hair color. <可對照的特徵與位置>
Do not idealize, beautify, restyle, or replace her face
with a generic attractive face.

<服裝>
Setting: <場景與光線>
Pose: <姿勢物理鏈與兩手交代，臉在四分之三側臉以內>
Camera: <比例、景別、景深>. Her face is in clear, sharp focus.
<風格> for the lighting and mood only, not for her face.
```

**第 2 輪**：用「調色濾鏡」的模板。整張疊色（`color overlay`）會跟「自然膚色」「保留花的粉色」打架，要把色偏限縮在陰影、霧、背景，並寫出要保留的顏色：

```
Keep her skin tones natural and <要保留的顏色，例如 the flowers a soft dusty rose pink>.
```

**檢查**：第 1 輪只看臉和手，跟原照比五官比例、痣、髮型，再數手指。臉不像就重生第 1 輪，不要帶著進第 2 輪修。第 2 輪看膚色有沒有被染色、要保留的顏色還在不在。

## 接著改還是回頭

Muse 設計上可以在同一個對話接著改，第三部成因 D（GPT 越改越糊）的規則不必照搬。但接著改不是無限的：

- 每輪出圖後**對照原圖**檢查：五官比例、痣的位置、膚質、整體色調。不是只比上一張——每輪漂一點，跟上一張比都看不出來。
- 漂了不要下「把臉改回來」——回到最後一張正確的版本，下載後重新上傳，從那張繼續。
- 同一個地方改三輪還不對，代表文字講不清，換一種描述方式（加參照物、改用畫面方向）。

## 界線

- **不一定是像素級濾鏡**。生成式修圖是重畫，不是套 LUT，寫了防護句細節仍可能被微調；除非 Muse 照上面的方法改用程式調色。證件照、正式照片、要求「除了顏色什麼都不能動」的，用 Lightroom、Snapseed、IG 內建濾鏡這類傳統工具。Muse 用在傳統濾鏡做不到的地方：重新打光、移除物件、修復破損、換天氣時段、風格化。
- **瘦臉、改五官比例風險最高**。輪廓一動辨識度就掉。幅度用 `slightly`，一次一個部位。
- **重度美顏與保留長相互斥**。要美顏 app 感就會像另一個人，事先講清楚讓使用者選。

## 實測後回填

以下依官方說明和其他編輯模型的經驗推出，Muse 上還沒驗證。實測結果改回對應段落：

- `beautiful`、`flawless` 這類詞在 Muse 上是否同樣會換臉
- `smile`、`gentle` 是否同樣被放大
- `sharpen`、`HD` 是否同樣過銳
- 接著改大約第幾輪開始漂
- 中文指令效果是否跟英文一樣
- 寫底片型號（如 `Fujicolor C200`）時，Muse 會不會順便加上刮痕、漏光或年代感
- Muse 能不能照指示用程式調色，讓臉和細節完全不動
- 請 Muse 記住的濾鏡名稱，之後喊名字套出來是否一致
- 用參考照生新圖時，拆兩輪（先生圖再套色）是否比一次做完更像本人
- 「韓系」這類地區美感詞限縮到光線氛圍後，臉是否還會被拉走
- Muse 從零生人物時，半身 BODY LOCK 的比例數字是否會被照著畫
- Muse 能不能照「肩寬不到 1.6 頭就重生」的標準自己檢查

---

# 輸出格式

GPT 生圖（第一到三部）回應照這個順序：

1. **診斷 / 讀取**：從參考照抽到哪些特徵；或噪點屬於哪類、依據是什麼；或這個構圖命中哪些高風險項。
2. **提示詞**：可直接貼上的完整內容，或標出原提示詞要刪的字。角色類務必附上可重複使用的 LOCK 區塊。
3. **原因**：簡短說明為什麼這樣寫——使用者下次才能自己判斷。
4. **界線**（僅在適用時）：這次做不到的部分直接講，並給替代方向。

Muse 修圖（第四部）改照這個順序：

1. **讀圖**：這張要做哪些事，依工作順序排成幾輪；用參考照生新圖時，先找出會讓臉跑掉的字。
2. **逐輪指令**：一輪一段可直接貼上的提示詞；要指位置的，寫明畫面方向和參照物。
3. **檢查點**：每輪出圖後對照原圖要看什麼。
4. **界線**（僅在適用時）：這次做不到、或該改用傳統修圖工具的部分。

不要為了顯得完整而把各部的技巧全列出來。只給當下用得到的。
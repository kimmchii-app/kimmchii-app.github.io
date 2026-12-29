// 捏圖提示詞清單：從 Notion「niji提示詞整合篇」的「提示詞」資料庫搬過來，照建立時間排。
// 新增提示詞就在陣列裡多加一筆，卡片會照這裡的順序排。
//   title 提示詞名稱，卡片和燈箱的標題
//   tags  標籤，可以放好幾個（可省略）。篩選鈕照這裡出現過的標籤產生
//   desc  補充說明，例如適用的版本（可省略）
//   images 範例圖（可省略）。dir 是放圖的資料夾，count 是張數
//          圖的檔名固定是 1.webp、2.webp…，每張再配一張寬 640 的縮圖 1-s.webp、2-s.webp…
//          第一張會當卡片封面，燈箱裡照編號排
//   text  提示詞本文，燈箱裡按「複製提示詞」會整段複製。原文的拼字照樣保留，不要順手改
//         用反引號 ` 包起來；本文裡如果有反引號，前面要加 \ 變成 \`
//         {人設}、(頭髮) 這類括號是要自己換掉的地方
window.PROMPTS = [
  {
    title: '財寶龍騎士',
    tags: ['奇幻', '魔法', '財寶', '龍', '女詞'],
    images: { dir: 'images/prompts/財寶龍騎士', count: 6 },
    text: `A woman, {人設}, wearing ornate black iron armor adorned with blue threads, she is holding a finely wand and lay down on the ground filled with treasures and gems, staring sharply forward, behind her is a black dragon with brilliant scales climbs on her body, the dragon about the same size as the woman, the scene filled with magic and vivid colors, Masterpiece, 4K quality`,
  },
  {
    title: 'NIJI塔羅牌 星星',
    tags: ['奇幻', '魔法', '塔羅牌', '女詞', '華麗'],
    text: `A woman {人設} holds a large blue vase filled with water, She wears a blue Athenian robe with a golden belt and stands by the lake, preparing to pour the water in, She looks up gazing at the starry sky, The sky above features a shimmering Milky Way, mirrored perfectly on the lake’s surface, making it appear as though she stands within the cosmos, a large golden six-pointed star outshines the others in the sky, The surrounding landscape is a clean, open meadow, with golden sparkles and silver threads drifting in the air, The atmosphere is serene, filled with the magic and symbolism of hope beneath a starlit night, Medium shot, front view, as an exquisite game card, in a vintage oil painting style, full-body portrait, a golden ornate border`,
  },
  {
    title: '沐浴月光的獨角獸(女)',
    tags: ['奇幻', '魔法', '獨角獸', '女詞'],
    text: `A woman with a single white-silver unicorn horn on her head, She has She has (頭髮) and luminous (眼睛), Dressed in an elegant white evening gown with forest leaf elements, she appears like a unicorn transformed into human form, She stands atop a forest pool, gazing up at the moonlight, The scene is filled with a magical, fantasy atmosphere under the full moon night,She stands on the surface of the water, looking up in admiration at the moonlight,which gently shines down from the sky onto her, there is a tree adorned with glowing pink petals, glowing pink petals and light orbs floating around, A golden thread winds around her, full shot, eye-level, front view, full-body portrait`,
  },
  {
    title: '沐浴月光的獨角獸(男)',
    tags: ['奇幻', '魔法', '獨角獸', '男詞'],
    text: `A Muscular man with a single white-silver unicorn horn on his forehead, He has (頭髮) and luminous (眼睛), He is draped in a silver and shimmering silk cloth with forest leaf elements, he appears like a unicorn transformed into human form, He stands atop a forest pool, gazing up at the moonlight, The scene is filled with a magical, fantasy atmosphere under the full moon night, He stands on the surface of the water, looking up in admiration at the moonlight, which gently shines down from the sky onto him, There is a tree adorned with glowing pink petals, with glowing pink petals and light orbs floating around, A golden thread winds around him, Full shot, eye-level, front view, full-body portrait`,
  },
  {
    title: '海邊的漂亮lady',
    tags: ['女詞', '淑女', '海邊', '帽子', '禮服'],
    images: { dir: 'images/prompts/海邊的漂亮lady', count: 7 },
    text: `A lady {人設}, wearing a ladylike {裙子顏色} plaid European-style outing dress and a European court-style bonnet , sits expressionlessly on a stone staircase, gazing into the distance, Around her stretches a bright sandy beach and a pristine sea, She holds a basket filled with fresh blue flowers, with the wind lifting the ribbons on her hat, Behind her stands a tall black weather vane, with flowing golden threads surrounding the scene, The scene depicts an elegant seaside afternoon, vintage oil painting style, 4K resolution`,
  },
  {
    title: '馬頭星雲',
    tags: ['奇幻', '女詞', '深空天體', '華麗', '馬', '禮服'],
    images: { dir: 'images/prompts/馬頭星雲', count: 10 },
    text: `A woman, {人設}, wearing a black and red gown with a flowing design loose, adorned with purple lace and gloves, The hem and waist of the dress adorned with purple roses, accessorized with delicate jewelry, a piece of semi-transparent black gauze adorned with glitter cover on her face, a black horse with red eyes standing behind her, the background a starry sky surrounded by darkness, A mysterious and vast night sky atmosphere, vintage oil painting aesthetic, golden ornate border`,
  },
  {
    title: 'NIJI塔羅牌 死神',
    tags: ['奇幻', '魔法', '塔羅牌', '女詞', '骷髏', '華麗'],
    images: { dir: 'images/prompts/NIJI塔羅牌-死神', count: 2 },
    text: `A skeleton and a girl, the skeleton wrapped in black cloth, tightly holding hands with the girl. A warm golden light radiates from their hands. The girl is dressed in white, emanating a holy white glow. They lie together among red and black flowers, as if experiencing a significant transition of life. An exquisite game card, vintage oil painting style, with a golden ornate border.`,
  },
  {
    title: 'NIJI塔羅牌 月亮',
    tags: ['奇幻', '魔法', '塔羅牌', '男詞', '華麗'],
    text: `A Muscular man, {人設}, dressed in white Greek attire with sliver sheer drapery flowing over him, Wearing a green laurel crown on his head, holding a silver hunting bow, he looks up at a massive golden full moon above him, while two hunting dogs stand at his side, gazing off in different directions, Green reeds sway across the meadow,with a winding green river visible in the distance, The setting is a vast meadow under a quiet and tranquil soild black night sky, with fireflies gently glowing green light around him, The moon is detailed with visible craters,designed in an exquisite game card style, vintage oil painting aesthetic, golden ornate border`,
  },
  {
    title: '龍面具',
    tags: ['龍', '男詞', '面具', '華麗', '極度困難'],
    text: `A man is wearing a ｛面具顏色｝Chinese-style dragon half mask but only cover on his mouth, The mask gold foil decorations, with large fangs on the mask, The mask gold foil decorations, Thin gaps between the teeth emit white smoke, Inside the dragon’s mouth his lips are visible, with smoke drifting out from them, ｛人設｝ A sharp and prideful and arrogant gaze as staring into the battlefield ahead, Only the upper shoulders and head are visible,front view, close up with the mask, Like a passionate anime scene, solid black background --no side view`,
  },
  {
    title: '半臉貓面具',
    tags: ['奇幻', '面具', '華麗', '貓', '半成品'],
    text: `A lady with {人設} is wearing a single eye side mask like a black cat face on her face, The cat mask has one eye and one ear on its structure, A proud face staring forward and a slight smile on her lips, shining stardust drifting in the scene, Only the upper shoulders and head are visible, front face view, full face showing, solid black background`,
  },
  {
    title: 'NIJI塔羅牌 太陽',
    tags: ['奇幻', '魔法', '獨角獸', '女詞', '塔羅牌', '華麗'],
    text: `A girl dressed in white Greek-style clothing, {人設}, with a unicorn horn on her forehead and a radiant smile on her face, She holds a large translucent red cloth that flows through the air, Under the sunlight, the sheer fabric glows in soft shades of red and gold, Golden sun tattoos adorn her body, It's a bright sunny day with the sun positioned directly overhead, casting its light across a field of sunflowers, in a vintage oil painting style, Medium shot, Full-body shot`,
  },
  {
    title: '機械手與小小人',
    tags: ['奇幻', '華麗', '機械', '手部'],
    text: `A massive mechanical arm extends upward from below, with visible machinery and gear structures along its surface, Glows and cracks run along the surface of the mechanical arm, a small girl dressed in traditional Tibetan clothing, she lying curled on the center of its palm, Her hand touch on the giant thumb, The enormous arm is adorned with gold and silver jewelry, and its fingernails are painted black, The scene radiates a magical yet comforting atmosphere, Wide shot, masterpiece`,
  },
  {
    title: 'NIJI塔羅牌 惡魔',
    tags: ['奇幻', '魔法', '惡魔', '男詞', '華麗'],
    text: `A Muscular male demon with black ram horns on his head, short red hair, and shining golden eyes, He wears a black collar around his neck, from which six chains extend in different directions, With a wicked and seductive smile, he gazes forward, Sitting on a red throne with legs crossed,A golden cloth drapes over his body, Red flame patterns radiate in the air, and firelight reflects on his face, One hand pulls the chains while the other reaches forward as if to grab something, Frontal view, eye-level perspective, Medium shot, half body, vintage oil painting style,Exquisite game card design, with a golden ornate border`,
  },
  {
    title: '浴火的天使',
    tags: ['奇幻', '魔法', '雙人詞', '天使', '火'],
    text: `A pair of angel lovers, the male angel with {男設}, the lady angel {女設}, both of them have red angel wings like fire with Glowing halos shining behind their heads, they both wearing Mythical and light flowing robes, they embrace each other deeply with Their wings wrapped around each other, A background with lovers deeply in love with each other in red Blazing flames of fierce fire burning around them, golden thread floating through the air, a magical twilight drama scene`,
  },
  {
    title: '男人啊，我要把你踩在腳下',
    tags: ['男詞', '腳部', '特殊場合', '浪漫', '極度困難'],
    text: `A Toned man lies flat on the ground, with rose petals scattered around him, His hand is wrapped with a red ribbon also winds around a woman's leg, connecting them with the same ribbon, A woman wearing a normal size red high heel and use a feet stands on his chest, The man looks up at woman's lag with a smirk, His hand holds the the red ribbon, side view, frontal framing, and medium shot, --no woman's body and hands, man's legs`,
  },
  {
    title: '抱著花的睡覺小精靈',
    tags: [],
    text: `A lady is a fairy, Her eyes are closed, as if she is receiving the essence and blessings of the flowers, she lay down on a a giant {花},She curls her body as if sleeping nestled within the petals, Her body is wrapped in green vines and petal-colored garments, She holds a glowing {花} in her arms, with small flowers blooming on the vines, The flower field is full of vitality and life, bathed in sunlight with golden and green bubbles drifting through the air, The scene radiates the warmth and brightness of spring. It is styled as an ornate game card with a golden border, Medium shot, Exquisite game card design, vintage oil painting style, with a golden ornate border`,
  },
  {
    title: '機械降神',
    tags: ['奇幻', '魔法', '女詞', '機械', '神感'],
    images: { dir: 'images/prompts/機械降神', count: 2 },
    text: `{人設/也可以不掛}, futuristic mechanical aura, with multiple joints made of mechanical components, glowing lights adorning its body, radiating holy brilliance and a halo, Its eyes lack emotion and warmth, descending divinely into the world with arms outstretched as if in welcome, her eyes gleam with shining mechanical light, surrounded by several humanoid mechanical arms, The mechanical parts on its body are composed of blue and purple hues, A sacred church background, filled with a solemn atmosphere, surrounded by glowing yellow radiance, resembling a church in the midst of worshiping a mechanical deity, high detail, close view, dynamic lighting, high fashion, powerful stance`,
  },
  {
    title: '機械日和',
    tags: ['奇幻', '女詞', '機械', '和服'],
    text: `A futuristic mechanical lady, with multiple joints made of mechanical components, . Its eyes lack emotion and warmth, In a Japanese-style tatami hall, clad in an ornate kimono adorned with various mechanical metal flowers, she resembles an elegant, noble Japanese lady, Her movements are refined and graceful, bathed in warm sunlight that contrasts with the coldness of the mechanical elements,［人設］,full body`,
  },
  {
    title: '最有錢的美人魚',
    tags: ['奇幻', '魔法', '財寶', '美人魚', '海邊'],
    text: `A beautiful mermaid with{人設} is looking at a gold coin in her hand, near a sunken ship at the seabed, with a tattered pirate flag, coins and jewels scattered inside the ship, in the deep sea with sparse light, surrounded by seaweed and coral, with a few fish nearby,`,
  },
  {
    title: 'NIJI塔羅牌 女祭司',
    tags: ['奇幻', '魔法', '塔羅牌', '女詞', '華麗', '教堂'],
    text: `A lady exuding nobility and seriousness, with a halo of sacred light behind her head, Sitting on a chair in the center of an elegant and solemn church, On her left and right are black and white pillars, respectively, She is dressed in white priestly robes, and the church is illuminated with colorful light streaming through stained glass,casting patterns on the floor, At her feet lies a decorative crescent moon totem at the center, depicted in a vintage oil painting style, in a medium shot, full body`,
  },
  {
    title: 'NIJI塔羅牌 女帝',
    tags: ['奇幻', '魔法', '塔羅牌', '女詞', '女王', '華麗'],
    text: `A woman dressed in an elegant all-white queenly outfit, holding a golden scepter, seated on a fully red velvet sofa, She wears a crown adorned with green branches and luxurious gold,A crown made of green leaves and gold, symbolizing the authority to grant life and the emblem of abundance,gazing gracefully and softly into the distance from a golden wheat field, Surrounded by a forest, the scene is filled with a peaceful and warm atmosphere,as if she is a woman radiating loving light,At her feet lies a golden heart-shaped shield, depicted in a vintage oil painting style,In the distance stands a magnificent castle, surrounded by vibrant greenery and rice stalks full of life and vitality,full body,multi-angle view`,
  },
  {
    title: '亙古占星師',
    tags: ['奇幻', '魔法', '占星', '華麗', '女詞'],
    text: `A woman,{人設}, wearing a white traditional Chinese robe adorned with golden patterns and a blue inner layer, holding a fan while gazing upward at the starry sky outside the window, beside her are scrolls and a telescope on the table, the room combining classical Chinese and astrological elements, surrounded by stone walls with wooden bookshelves and framed paintings, vintage oil painting texture, shimmering threads drifting in the air, Medium shot, side view,`,
  },
  {
    title: '石泣的淑女',
    tags: ['女詞', '淑女', '天使', '石像', '墓碑'],
    text: `A woman, {人設}, she is wearing an elegant blue classical dress, A forlorn look in her eyes, she leaning forward on the tombstone in front of her, its carvings blurred and covered with moss, beside it a small angel statue with hands clasped and head bowed, the background a forest cemetery with other tombstones and stone fences, sunlight filtering through the leaves onto the grass, as an exquisite game card, in a vintage oil painting style`,
  },
  {
    title: '天使與惡魔的原罪',
    tags: ['奇幻', '魔法', '華麗', '惡魔', '天使', '雙人詞', '浪漫', '神感'],
    text: `A couple, the man is a demon, the woman is an angel, A muscular male demon with a pair of black horns on his forehead, and short black hair that fades to red at the tips, red burning eyes, while the woman has long hair that fades from black to blue, he is draped in white cloth, she is draped in gold cloth, The demon's wings and the angel's wings wrap around them both, Their hands holding an red apple together, gaze intently at the apple, each taking a bite from one side, like an ancient, romantic yet forbidden love, A golden thread winds around the two of them. Half-body photo`,
  },
  {
    title: 'cuntissimo 歐式花禮裙',
    tags: ['淑女', '花', '女詞', '禮服', '華麗', '帽子'],
    text: `A lady with {人設}, she is wearing A colorful European-style gown adorned with many flowers, a large flower hat on her head, exuding ladylike elegance, standing on the balcony of a luxurious mansion under bright, sunny weather. She appears as a proud yet sun-enjoying lady, with a view of a green garden maze and a swimming pool outside the window, multi-angle view, dream style,`,
  },
  {
    title: 'NIJI塔羅牌 皇帝',
    tags: ['奇幻', '魔法', '塔羅牌', '男詞', '華麗'],
    text: `A Muscular man depicted as a lofty emperor, draped in a red cloak and wearing iron armor, seated on a marble chair, He holds a golden orb symbolizing authority in one hand and a luxurious golden scepter in the other, The marble chair is adorned with goat-shaped relief carvings, surrounded by red and orange mountains, The sun and gray clouds illuminate the land, with sunlight reflecting off the red cloak, rendered in a vintage oil painting style, full body`,
  },
  {
    title: 'NIJI塔羅牌 愚者',
    tags: ['奇幻', '魔法', '塔羅牌', '女詞', '男詞'],
    text: `A (lady/man) dressed in a clown outfit, wearing a colorful yet faded costume and hat, holding a patterned fabric bag, walking along a cliff's edge, with a large white dog by its side, Filled with sunlight rays and a warm atmosphere, in a medium shot, from an extreme top-down perspective, depicted in a vintage oil painting style`,
  },
  {
    title: 'NIJI塔羅牌 教皇',
    tags: ['塔羅牌', '男詞', '華麗', '宗教感'],
    text: `A male pope exuding wisdom and majesty, dressed in deep red velvet papal robes, wearing a necklace with a cross, and holding a papal scepter, He wears a golden tiara on his head and is revered by people inside an elegant yet solemn church, nd the church is illuminated with colorful light streaming through stained glass,The pope stands between two pillars,gazing at the people with a serious expression, a circular halo resembling that of a deity glowing behind him,depicted in a vintage oil painting style,full body,panoramic view`,
  },
  {
    title: '老舊的天使石像',
    tags: ['暗黑', '天使', '石像', '教堂'],
    text: `An old stone statue of a female angel, exuding a quiet and cold atmosphere. The angel's wings are chipped and somewhat damaged, with the statue mounted on a fountain. The statue bears traces of moss and cracks, In a dense forest, only a few animals accompany the angel fountain statue,`,
  },
  {
    title: 'NIJI塔羅牌 戀人',
    tags: ['奇幻', '魔法', '塔羅牌', '華麗', '雙人詞', '天使'],
    text: `A pair of angel lovers, the male angel with {男性人設} and {男性翅膀顏色}, the lady angel with {女性人設} with {女性翅膀顏色},filled with an atmosphere of holy blessings and love, in the scene of the Garden of Eden,with a red mountain and a sky of colorful clouds in the background, in an apple orchard and meadow, filled with {可以調整的光點顏色} specks of light and a magical atmosphere, in a retro oil painting style,full body,far view,`,
  },
  {
    title: 'NIJI塔羅牌 戰車',
    tags: ['奇幻', '魔法', '塔羅牌', '男詞', '華麗'],
    text: `A chariot pulled by a black lion and a white lion,With a proud smile on his face, the gallant warrior charges forward on the chariot,The warrior wears golden armor, Surrounded by cheering crowds and fluttering celebratory streamers,with a castle {he/she} protects in the background, The warrior holds a glowing golden spear in {his/her} hand,The sky is illuminated with the blazing sun’s rays and heavy clouds,with distinct light and shadow creating reflections on the chariot and armor, exuding a proud and powerful atmosphere, in a retro oil painting style,Medium shot`,
  },
  {
    title: 'NIJI塔羅牌 力量',
    tags: ['奇幻', '魔法', '塔羅牌', '女詞', '華麗', '獅子'],
    text: `A fairy wearing a crown made of grass adorned with small red flowers, dressed in a white gown, gazing gently at a red lion beside her, The lion lies tamely by her side, adorned with blooming flowers placed by the fairy, The background features a lush green meadow and a golden dusk sky, with the wind stirring specks of light across the grass, dotted with small white flowers. Medium shot perspective, full body,retro oil painting style`,
  },
  {
    title: 'NIJI塔羅牌 隱者',
    tags: ['奇幻', '魔法', '塔羅牌', '男詞'],
    text: `A mature man wearing a {斗篷顏色} cloak, wearing a white robe with golden trim under the cloak,holding a lantern and a wooden staff. The lantern emits warm orange light and golden specks, illuminating the darkness, The surrounding light is dim, revealing only the man’s face through the lantern’s glow, The cloak shimmers with faint patterned light and golden edges, exuding a mysterious and magical atmosphere,retro oil painting style,full body`,
  },
  {
    title: 'NIJI塔羅牌 命運之輪',
    tags: ['奇幻', '魔法', '塔羅牌', '華麗', '無人詞'],
    text: `A giant spinning wheel, surrounded by a lot of winged {各種動物}, The wheel has a black-and-white rustic color scheme, with a red pointer in the center, The spinning wheel is at the very center of the image,Like a guideline pointing the direction,The background features a gradient of red and blue sky with clouds, filled with a fantastical and magical atmosphere, depicted in a retro oil painting style,From an extreme overhead perspective`,
  },
  {
    title: 'NIJI塔羅牌 魔術師',
    tags: ['奇幻', '魔法', '塔羅牌', '女詞'],
    text: `A female with {人設} is holding a wooden magic wand, with a table in front of {her/his} displaying a golden chalice and a sword, a large bag of gold coins placed on the tabletop, Surrounding with red flowers and {可添加喜歡的物件}, with the background set in a garden brimming with magical and lively energy, Colorful bubbles float around,  and the sky features a golden full moon paired with clouds exuding a mysterious purple aura,depicted in a vintage oil painting style,in a medium shot, --no holding a sword`,
  },
  {
    title: 'NIJI塔羅牌 正義',
    tags: ['奇幻', '魔法', '塔羅牌', '女詞', '華麗'],
    text: `A goddess's eyes are Eyes blindfolded with white cloth, gazes forward, holding a sword and scales, background is lies a battlefield strewn with used weapons and shields, She wears golden armor and a white Greek-style dress, raising the scales high to let sunlight shine upon them, the scales gleaming with radiant light,blue flames burning on the goddess, In a frontal pose, depicted in a retro oil painting style, as an exquisite game card with an ornate golden border,medium shot,Filled with a magical and radiant atmosphere,long shot`,
  },
  {
    title: 'NIJI塔羅牌 倒吊人',
    tags: ['奇幻', '魔法', '塔羅牌', '男詞', '華麗', '顛倒'],
    text: `A male hung upside down on a tree, a halo of holy light behind his head, with green vines and clusters of purple grapes wrapped around the branches, The male has long hair and a muscular build,Sunlight filters through the grapevines into the tree,with a smile on the man’s face as he looks at the small birds around him,A magical elf flies beside the male, illuminating the man’s body, Several blue birds perch on the branches, The man is draped in red cloth,which is also entwined with the branches,Sunlight and the atmosphere of spring, depicted in a retro oil painting style, as an exquisite game card with a golden border, --no Upright`,
  },
  {
    title: '魔性之女',
    tags: ['女詞', '華麗', '和服', '禮服'],
    text: `A woman wears a luxurious Japanese kimono and a black sunglasses on her face, with the lower skirt designed in layered tiers reminiscent of a lady's gown, {人設},Her hair is styled into a traditional Japanese updo, adorned with golden ornaments and flowers, The kimono is embroidered with golden threads and peony motifs, giving her attire an aura of elegance and grandeur, standing front-facing with a straight, commanding, and confident posture, She is in a dimly lit red-toned Japanese room, with a white sliding door behind her decorated in ukiyo-e style drawing with cranes and a mountain-and-water landscape, High-end texture, 4K resolution --no side view --stylize 500`,
  },
  {
    title: '演奏家 狂風暴雨篇',
    tags: ['小提琴', '演奏', '海邊', '暴雨', '女詞'],
    text: `A woman, {人設}, closed eyes and blank expression, wearing a white elegant dress that flows like ocean waves, strong wind blowing through her hair and hair accessories, she stands on a rocky shore playing the violin, The violin has golden-edged trim but it is worn and cracked, waves crashing and curling around the rocks, Rain streaks pouring around, lightless Dark clouds and lightning filling the sky with heavy rain and fierce wind, birds flying across from above, a stormy atmosphere with no light, embracing the force of the storm, medium-close view, standing at the center of the scene, front face view, a slight upward angle from below, vintage oil painting style, 4K resolution`,
  },
  {
    title: '航海淑女',
    tags: ['女詞', '淑女', '海邊', '船', '帽子'],
    text: `A woman, {人設}, wearing a red lady’s dress with white lace and decorative trim along the hem and lining stands at the bow of a ship, the clear blue sea breeze flowing around her, On her head rests a lady's straw hat with red ribbons tied around it, She gazes into the distance as a few seagulls fly across the clear sky, which is free of clouds, bathed in the soft light of summer, vintage oil painting style, Golden threads drift through`,
  },
  {
    title: '天鵝座與擁抱羽毛的女子',
    tags: ['奇幻', '魔法', '深空天體', '女詞', '天鵝', '羽毛'],
    text: `A woman, {人設}, dressing adorned with a pure white flowing gauze gown and accented by white wings, sits by the lakeside, The heavens are filled with countless stars and a glowing Milky Way in bright green and purple hues, Swans rest beside her, adding to the tranquil atmosphere of a summer night, She holds in her hands a crystal-clear glowing orb, with a single white feather at its center, Golden threads drift through the mysterious sky, while the blue lake reflects the starlight, The entire scene is rendered in a vintage oil painting style, 4K resolution, front face`,
  },
  {
    title: '復古飛機與草地淑女',
    tags: ['女詞', '淑女', '飛機', '帽子'],
    text: `A woman, {人設}, wearing a ladylike {服裝顏色} European-style outing dress, sits on the green grass of a hill, wearing a {帽子顏色} round hat adorned with a white feather on her head, She looks up at the sky, with a cloudless blue sky as the background, A retro red airplane flies in the sky, appearing large behind the female, A gentle breeze lifts her hair, Depicted in a retro oil painting style, with a golden border, in 4K resolution, front-facing, close up on woman's face`,
  },
  {
    title: '船底座與天舟女子',
    tags: ['奇幻', '魔法', '深空天體', '女詞', '華麗'],
    text: `A lady has {人設} is rowing a boat, dressed in deep blue Athenian-style attire and white sheer veil with golden waist ornaments and headpieces, She rows upon a white starry galaxy, holding a wooden oar, standing on a wooden boat, gazing upward at the starry sky, The night sky is a vivid gradient of deep blue, orange, and dark red nebula colors, blending together in a cloud-like misty patter, capturing a serene night, The scene is rendered as an exquisite game card, vintage oil painting style, framed with a golden border, the scene is shown from a low angle, focusing on a close-up of the woman’s face, front face view`,
  },
  {
    title: '夏季河塘邊的鞦韆淑女',
    tags: ['女詞', '淑女', '河', '鞦韆'],
    text: `a lady has {人設}, wearing a ladylike {裙子顏色} European-style outing dress and a European court-style bonnet sits barefoot on a swing over a tranquil green lake, Her face is expressionless as she gazes elsewhere, her feet and the surface of the lake, The dark brown ropes of the swing are entwined with green vines, lush green forests and tall grasses around the lack, and reeds grow dotted with small red flowers in the forest, Butterflies and dragonflies flit around, and there is a gap between, Soft lighting and tones, evoking a serene and leisurely afternoon atmosphere, vintage oil painting style, eye level view, with a golden ornate border, 4K resolution`,
  },
  {
    title: '枯萎玫瑰、女巫、血月',
    tags: ['奇幻', '魔法', '女詞', '華麗', '花', '暗黑'],
    text: `A woman, {人設}, a black veil draped over her head, adorned with withered dark red roses, a black cloak over her shoulders, detailed with black lace at the shoulders, wearing a red European-style gown and black lace gloves on her hands, holding a bouquet of dried dark red roses in her hand, a red fill moon in the sky, surrounded by a dark forest and red candle flames, her gaze firm and focused forward, front view, close-up perspective, vintage oil painting style`,
  },
  {
    title: '日月石與魔法師',
    tags: ['奇幻', '魔法', '女詞', '華麗'],
    images: { dir: 'images/prompts/日月石與魔法師', count: 8 },
    desc: 'NIJI 7詞',
    text: `A semi-realistic style filled with a magical and dreamy atmosphere, soft tones and delicate lighting, blending the ornate elegance of Baroque decoration with the mystique of starry stone carvings, combining a gentle, tranquil mood with the mature and graceful aura of the woman, like an exquisite fantasy oil painting, radiating a quiet and sacred feeling, delicate curves, half-realistic lady photo, Evenly balanced facial features, half body shot, front face, soft and gentle gaze, Soft lighting

A woman with a mature and graceful aura, she has {人設}, a sun and a moon decorative Orb are Surrounding by her side, orb are emitting a soft orange glow, she is holding a magic book in her hands, sleepy expression on her face, wearing a puffy pure white pajama with sleeves and edges decorated with lace, the book cover made of brown leather with four golden corners is opened and resting in her hands, golden Baroque ornament border on A sky stone-carved background's side`,
  },
  {
    title: '燈塔佳人',
    tags: ['女詞', '海邊', '禮服', '言鐶舂'],
    images: { dir: 'images/prompts/燈塔佳人', count: 2 },
    text: `full body shot, three-quarter back view, eye-level angle, an elegant seaside scene, a woman standing at the railing of a seaside balcony, resting her hands on the rail, glancing back over her shoulder at the viewer, a tall white and pale blue lighthouse rising behind her, its lantern room above her head, wearing a flowing white off-shoulder dress with a lace-up corset back, seashell and starfish motifs on the skirt, flower garlands wrapped around her wrists and upper arms, (頭髮造型+顏色), blowing in the wind, (眼睛顏色), soft gentle gaze, seagulls flying across a clear sky, pastel ribbons fluttering in the sea breeze, small fishing boats on the distant sea, soft diffused light, pastel colors, low saturation, an ornate muted gold art nouveau ocean-themed decorative border frame, a squid in the bottom corner with its tentacles curling around the frame, masterpiece`,
  },
  {
    title: '燈塔佳人(男)',
    tags: ['男詞', '海邊', '言鐶舂'],
    images: { dir: 'images/prompts/燈塔佳人(男)', count: 2 },
    text: `full body shot, three-quarter back view, eye-level angle, an elegant seaside scene, a young man standing at the railing of a seaside balcony, resting his hands on the rail, glancing back over his shoulder at the viewer, a tall white and pale blue lighthouse rising behind him, its lantern room above his head, wearing a loose flowing white shirt with a lace-up back, tucked into light blue trousers, seashell and starfish embroidery on the shirt, flower garlands wrapped around his wrists and upper arms, (頭髮顏色與造型), blowing in the wind, (眼睛), soft gentle gaze, seagulls flying across a clear sky, pastel ribbons fluttering in the sea breeze, small fishing boats on the distant sea, soft diffused light, pastel colors, low saturation, an ornate muted gold art nouveau ocean-themed decorative border frame, a squid in the bottom corner with its tentacles curling around the frame, masterpiece`,
  },
];

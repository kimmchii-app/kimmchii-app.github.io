function CharacterStatus({ location = "合租房・尚川的房間", time = "11/03 20:40", camera = "開", myOutfit = "寬鬆白T恤、棉質短褲", chuanOutfit = "灰色無袖背心、黑色棉褲", myAction = "站在房門口", chuanAction = "彎腰調整燈架", thought = "再靠近一點，鏡頭才拍得到。" }) {
  const clean = (v = "", fallback = "") => {
    const s = v === null || v === undefined ? "" : String(v).trim();
    return s || fallback;
  };
  const locText = clean(location, "未定");
  const timeText = clean(time, "--/-- --:--");
  const camText = clean(camera, "");
  const myWear = clean(myOutfit, "未提及");
  const chuanWear = clean(chuanOutfit, "未提及");
  const myAct = clean(myAction, "無動作");
  const chuanAct = clean(chuanAction, "無動作");
  const inner = clean(thought, "（沉默不語）");

  const camOff = /關|沒|未|停|off/i.test(camText);
  const isRec = !camOff && /開|錄|拍|rec|on/i.test(camText);
  const chuanName = isRec ? "小河老師" : "尚川";

  const hourMatch = timeText.match(/(\d{1,2}):\d{2}/);
  const hour = hourMatch ? Number(hourMatch[1]) : 20;
  const isNight = hour >= 19 || hour < 6;
  const isDusk = hour >= 17 && hour < 19;
  const headerTone = isNight
    ? "bg-gradient-to-br from-[#241A3A] via-[#18121F] to-[#120F17]"
    : isDusk
      ? "bg-gradient-to-br from-[#45233A] via-[#1F1626] to-[#120F17]"
      : "bg-gradient-to-br from-[#453B63] via-[#272036] to-[#120F17]";
  const periodLabel = isNight ? "夜間" : isDusk ? "黃昏" : "日間";
  const frameTone = isRec
    ? "border-[rgba(255,77,77,0.55)] shadow-[inset_0_0_14px_rgba(255,77,77,0.14)]"
    : "border-[#2A2338] shadow-[inset_0_1px_0_rgba(255,255,255,0.08)]";
  const corner = isRec ? "border-[#FF4D4D]" : "border-[rgba(201,162,74,0.75)]";

  return (
    <div className="mx-auto w-full max-w-[380px] rounded-2xl border border-[#2A2338] bg-[#120F17] p-1.5 text-sm font-medium text-[#ECE7F3] shadow-[0_6px_18px_rgba(0,0,0,0.65)]">
      <div className="mb-1 flex items-center justify-between gap-2 px-1.5 pt-0.5 text-[11px] font-medium">
        {isRec ? (
          <span className="flex shrink-0 items-center gap-1.5 rounded-full border border-[#FF4D4D] px-2 py-px tracking-[0.14em] text-[#FF8A8A]">
            <span aria-hidden="true" className="h-1.5 w-1.5 rounded-full bg-[#FF4D4D] shadow-[0_0_8px_#FF4D4D] animate-pulse motion-reduce:animate-none" />
            <span>REC 錄影中</span>
          </span>
        ) : camOff ? (
          <span className="flex shrink-0 items-center gap-1.5 rounded-full border border-[#3A3350] px-2 py-px tracking-[0.14em] text-[#A39DB2]">
            <span aria-hidden="true" className="h-1.5 w-1.5 rounded-full border border-[#A39DB2]" />
            <span>鏡頭關著</span>
          </span>
        ) : (
          <span aria-hidden="true" className="h-px w-8 bg-[rgba(201,162,74,0.6)]" />
        )}
        <span className="min-w-0 truncate tracking-[0.2em] text-[#9A7AE2]">小河老師・鏡位筆記</span>
      </div>

      <div className={`relative overflow-hidden rounded-xl border bg-[#15111C] transition-colors duration-300 ${frameTone}`}>
        <div className={`relative border-b border-[#2A2338] px-4 py-3 transition-colors duration-300 ${headerTone}`}>
          <span aria-hidden="true" className="pointer-events-none absolute left-1/3 top-0 h-full w-px bg-[rgba(255,255,255,0.05)]" />
          <span aria-hidden="true" className="pointer-events-none absolute left-2/3 top-0 h-full w-px bg-[rgba(255,255,255,0.05)]" />
          <span aria-hidden="true" className="pointer-events-none absolute left-0 top-1/3 h-px w-full bg-[rgba(255,255,255,0.05)]" />
          <span aria-hidden="true" className="pointer-events-none absolute left-0 top-2/3 h-px w-full bg-[rgba(255,255,255,0.05)]" />
          <span aria-hidden="true" className={`pointer-events-none absolute left-1.5 top-1.5 h-2.5 w-2.5 border-l border-t ${corner}`} />
          <span aria-hidden="true" className={`pointer-events-none absolute right-1.5 top-1.5 h-2.5 w-2.5 border-r border-t ${corner}`} />
          <span aria-hidden="true" className={`pointer-events-none absolute bottom-1.5 left-1.5 h-2.5 w-2.5 border-b border-l ${corner}`} />
          <span aria-hidden="true" className={`pointer-events-none absolute bottom-1.5 right-1.5 h-2.5 w-2.5 border-b border-r ${corner}`} />

          <div className="relative flex flex-wrap items-center justify-between gap-2">
            <span className="flex items-center gap-1 text-xs font-medium text-[#A39DB2]">
              <MapPin className="h-3.5 w-3.5 shrink-0 text-[#C9A24A]" />
              <span>當前地點</span>
            </span>
            <span className="flex items-center gap-1.5 font-mono text-xs font-semibold tabular-nums text-[#ECE7F3]">
              <Clock className="h-3 w-3 shrink-0 text-[#C9A24A]" />
              <span>{timeText}</span>
              <span className="font-sans text-[11px] font-medium text-[#A39DB2]">· {periodLabel}</span>
            </span>
          </div>
          <p className="relative mt-0.5 break-words text-[17px] font-bold leading-snug text-white">
            {locText}
          </p>
        </div>

        <div className="space-y-1.5 px-2.5 py-2">
          <div className="grid grid-cols-2 gap-2 border-b border-[#2A2338] pb-1">
            <div className="flex min-w-0 items-center gap-1.5">
              <span aria-hidden="true" className="h-2 w-2 shrink-0 rounded-full bg-[#A39DB2]" />
              <span className="text-xs font-bold text-[#A39DB2]">我</span>
            </div>
            <div className="flex min-w-0 items-center gap-1.5">
              <span aria-hidden="true" className="h-2 w-2 shrink-0 rounded-full bg-[#9A7AE2]" />
              <span className="text-xs font-bold text-[#B49CF0]">{chuanName}</span>
            </div>
          </div>

          <div className="grid grid-cols-2 gap-2">
            <div className="min-w-0 rounded-lg border border-[#2A2338] bg-[#1A1622] px-2 py-1.5">
              <p className="flex items-center gap-1 text-[11px] font-medium text-[#A39DB2]">
                <Shirt className="h-3 w-3 shrink-0" />
                <span>當前衣著</span>
              </p>
              <p className="mt-0.5 break-words text-sm font-medium leading-snug text-[#ECE7F3]">
                {myWear}
              </p>
            </div>
            <div className="min-w-0 rounded-lg border border-[#2A2338] bg-[#1A1622] px-2 py-1.5">
              <p className="flex items-center gap-1 text-[11px] font-medium text-[#B49CF0]">
                <Shirt className="h-3 w-3 shrink-0" />
                <span>當前衣著</span>
              </p>
              <p className="mt-0.5 break-words text-sm font-medium leading-snug text-[#ECE7F3]">
                {chuanWear}
              </p>
            </div>
          </div>

          <div className="grid grid-cols-2 gap-2">
            <div className="min-w-0 rounded-lg border border-[#2A2338] bg-[#1A1622] px-2 py-1.5">
              <p className="flex items-center gap-1 text-[11px] font-medium text-[#A39DB2]">
                <Footprints className="h-3 w-3 shrink-0" />
                <span>動作</span>
              </p>
              <p className="mt-0.5 break-words text-sm font-medium leading-snug text-[#ECE7F3]">
                {myAct}
              </p>
            </div>
            <div className="min-w-0 rounded-lg border border-[#2A2338] bg-[#1A1622] px-2 py-1.5">
              <p className="flex items-center gap-1 text-[11px] font-medium text-[#B49CF0]">
                <Footprints className="h-3 w-3 shrink-0" />
                <span>動作</span>
              </p>
              <p className="mt-0.5 break-words text-sm font-medium leading-snug text-[#ECE7F3]">
                {chuanAct}
              </p>
            </div>
          </div>
        </div>

        <div className="mx-2.5 mb-2.5 rounded-r-lg border-l-2 border-l-[#C9A24A] bg-[#1F1A29] px-3 py-2">
          <div className="flex flex-wrap items-center gap-x-1.5 text-[11px] font-bold text-[#C9A24A]">
            <MessageSquareQuote className="h-3.5 w-3.5 shrink-0" />
            <span>尚川・內心想法</span>
            {isRec ? <span className="font-medium text-[#A39DB2]">鏡頭拍不到的</span> : null}
          </div>
          <p className="mt-0.5 break-words font-['Noto_Serif_TC','Songti_TC','PMingLiU',serif] text-[15px] font-semibold leading-snug text-white">
            {inner}
          </p>
        </div>
      </div>
    </div>
  );
}

function CharacterStatus({ location = "工程部課長辦公室", time = "10/02 17:40", myOutfit = "米白針織衫、黑色長褲", qiOutfit = "白襯衫捲起袖口、深灰西裝褲", myAction = "抱著圖筒站在桌邊", qiAction = "單手翻著交接清單", thought = "小朋友今天又被誰欺負了。" }) {
  const clean = (v = "", fallback = "") => {
    const s = v === null || v === undefined ? "" : String(v).trim();
    return s || fallback;
  };
  const locText = clean(location, "未定");
  const timeText = clean(time, "--/-- --:--");
  const myWear = clean(myOutfit, "未提及");
  const qiWear = clean(qiOutfit, "未提及");
  const myAct = clean(myAction, "無動作");
  const qiAct = clean(qiAction, "無動作");
  const inner = clean(thought, "（沉默不語）");

  const hourMatch = timeText.match(/(\d{1,2}):\d{2}/);
  const hour = hourMatch ? Number(hourMatch[1]) : 18;
  const isNight = hour >= 19 || hour < 6;
  const isDusk = hour >= 17 && hour < 19;
  const headerTone = isNight
    ? "bg-gradient-to-r from-[#07131F] via-[#0A1B2C] to-[#0C2135]"
    : isDusk
      ? "bg-gradient-to-r from-[#3B3420] via-[#1B2F44] to-[#0C2135]"
      : "bg-gradient-to-r from-[#1D4A70] via-[#153655] to-[#0C2135]";
  const periodLabel = isNight ? "夜間" : isDusk ? "黃昏" : "日間";

  return (
    <div className="mx-auto w-full max-w-[380px] rounded-md border border-[#35597A] bg-[#0C2135] p-1.5 text-sm font-medium text-[#E6EFF7] shadow-[0_6px_18px_rgba(0,0,0,0.65)]">
      <div className="mb-1 flex items-center gap-2 px-1 pt-0.5 font-mono text-[11px] font-medium text-[#9CB3C7]">
        <span className="shrink-0">工程部</span>
        <span aria-hidden="true" className="h-1.5 flex-1 rounded-sm bg-[#F0B429] bg-[repeating-linear-gradient(135deg,#F0B429_0px,#F0B429_6px,#14202B_6px,#14202B_12px)]" />
        <span className="shrink-0">圖號 QL-09</span>
      </div>

      <div className="relative overflow-hidden rounded-sm border border-[#2C4A66] bg-[#0F2740] shadow-[inset_0_1px_0_rgba(140,198,239,0.14)]">
        <div className={`relative border-b border-[#2C4A66] px-3 py-2 transition-colors duration-300 ${headerTone}`}>
          <span aria-hidden="true" className="pointer-events-none absolute inset-0 bg-[linear-gradient(rgba(150,200,240,0.09)_1px,transparent_1px),linear-gradient(90deg,rgba(150,200,240,0.09)_1px,transparent_1px)] bg-[length:16px_16px]" />
          <div className="relative flex flex-wrap items-center justify-between gap-2">
            <span className="flex items-center gap-1 text-xs font-medium text-[#9CB3C7]">
              <MapPin className="h-3.5 w-3.5 shrink-0 text-[#F5C75A]" />
              <span>當前地點</span>
            </span>
            <span className="flex items-center gap-1.5 font-mono text-xs font-semibold tabular-nums text-[#E6EFF7]">
              <span
                aria-hidden="true"
                className={isNight || isDusk
                  ? "h-2 w-2 rounded-full bg-[#F0B429] shadow-[0_0_6px_#F0B429] animate-pulse motion-reduce:animate-none"
                  : "h-2 w-2 rounded-full bg-[#F0B429]"}
              />
              <Clock className="h-3 w-3 shrink-0 text-[#F5C75A]" />
              <span>{timeText}</span>
              <span className="font-sans text-[11px] font-medium text-[#9CB3C7]">· {periodLabel}</span>
            </span>
          </div>
          <p className="relative mt-0.5 break-words text-[17px] font-bold leading-snug text-white">
            {locText}
          </p>
        </div>

        <div className="space-y-1.5 px-2.5 py-2">
          <div className="grid grid-cols-2 gap-2 border-b border-dashed border-[#2C4A66] pb-1">
            <div className="flex min-w-0 items-center gap-1.5">
              <span aria-hidden="true" className="h-2 w-2 shrink-0 border border-[#9CB3C7]" />
              <span className="text-xs font-bold text-[#9CB3C7]">我</span>
            </div>
            <div className="flex min-w-0 items-center gap-1.5">
              <span aria-hidden="true" className="h-2 w-2 shrink-0 bg-[#6CC39A]" />
              <span className="text-xs font-bold text-[#6CC39A]">祁楝深</span>
            </div>
          </div>

          <div className="grid grid-cols-2 gap-2">
            <div className="min-w-0 rounded-sm border border-[#24435F] bg-[#112B45] px-2 py-1.5">
              <p className="flex items-center gap-1 text-[11px] font-medium text-[#9CB3C7]">
                <Shirt className="h-3 w-3 shrink-0" />
                <span>當前衣著</span>
              </p>
              <p className="mt-0.5 break-words text-sm font-medium leading-snug text-[#E6EFF7]">
                {myWear}
              </p>
            </div>
            <div className="min-w-0 rounded-sm border border-[#24435F] bg-[#112B45] px-2 py-1.5">
              <p className="flex items-center gap-1 text-[11px] font-medium text-[#6CC39A]">
                <Shirt className="h-3 w-3 shrink-0" />
                <span>當前衣著</span>
              </p>
              <p className="mt-0.5 break-words text-sm font-medium leading-snug text-[#E6EFF7]">
                {qiWear}
              </p>
            </div>
          </div>

          <div className="grid grid-cols-2 gap-2">
            <div className="min-w-0 rounded-sm border border-[#24435F] bg-[#112B45] px-2 py-1.5">
              <p className="flex items-center gap-1 text-[11px] font-medium text-[#9CB3C7]">
                <Footprints className="h-3 w-3 shrink-0" />
                <span>動作</span>
              </p>
              <p className="mt-0.5 break-words text-sm font-medium leading-snug text-[#E6EFF7]">
                {myAct}
              </p>
            </div>
            <div className="min-w-0 rounded-sm border border-[#24435F] bg-[#112B45] px-2 py-1.5">
              <p className="flex items-center gap-1 text-[11px] font-medium text-[#6CC39A]">
                <Footprints className="h-3 w-3 shrink-0" />
                <span>動作</span>
              </p>
              <p className="mt-0.5 break-words text-sm font-medium leading-snug text-[#E6EFF7]">
                {qiAct}
              </p>
            </div>
          </div>
        </div>

        <div className="relative mx-2 mb-2 mt-1.5 rounded-sm border border-[#D9D5C6] border-l-4 border-l-[#2B6A4E] bg-[#F3F1E8] px-2.5 py-2 text-[#1D2833] shadow-[0_6px_12px_-6px_rgba(0,0,0,0.7)]">
          <span aria-hidden="true" className="absolute -top-1.5 right-5 h-3 w-10 -rotate-3 bg-[rgba(240,180,41,0.72)]" />
          <div className="flex items-center gap-1.5 text-[11px] font-bold text-[#5B6672]">
            <MessageSquareQuote className="h-3.5 w-3.5 shrink-0 text-[#2B6A4E]" />
            <span>祁楝深・內心想法</span>
          </div>
          <p className="mt-0.5 break-words text-sm font-semibold leading-snug text-[#1D2833]">
            {inner}
          </p>
        </div>
      </div>
    </div>
  );
}

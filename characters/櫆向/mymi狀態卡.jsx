function CharacterStatus({ location = "洋館二樓起居室", time = "11/03 21:40", myOutfit = "白色絲質睡袍", kuiOutfit = "黑襯衫、深灰西裝褲", myAction = "倚在窗邊", kuiAction = "把餐盤放到桌上", thought = "這不算逾越，我只是照交代做。" }) {
  const clean = (v = "", fallback = "") => {
    const s = v === null || v === undefined ? "" : String(v).trim();
    return s || fallback;
  };
  const locText = clean(location, "未定");
  const timeText = clean(time, "--/-- --:--");
  const myWear = clean(myOutfit, "未提及");
  const kuiWear = clean(kuiOutfit, "未提及");
  const myAct = clean(myAction, "無動作");
  const kuiAct = clean(kuiAction, "無動作");
  const inner = clean(thought, "（沉默不語）");

  const hourMatch = timeText.match(/(\d{1,2}):\d{2}/);
  const hour = hourMatch ? Number(hourMatch[1]) : 21;
  const isNight = hour >= 19 || hour < 6;
  const isDusk = hour >= 17 && hour < 19;
  const windowTone = isNight
    ? "bg-gradient-to-b from-[#2A1E3D] via-[#22151A] to-[#1F130C]"
    : isDusk
      ? "bg-gradient-to-b from-[#5A1C28] via-[#2C1612] to-[#1F130C]"
      : "bg-gradient-to-b from-[#5C4226] via-[#33221A] to-[#1F130C]";
  const periodLabel = isNight ? "夜間" : isDusk ? "黃昏" : "日間";

  const spokes = [
    "rotate-[-15deg]", "rotate-[-30deg]", "rotate-[-45deg]", "rotate-[-60deg]", "rotate-[-75deg]", "rotate-[-90deg]",
    "rotate-[-105deg]", "rotate-[-120deg]", "rotate-[-135deg]", "rotate-[-150deg]", "rotate-[-165deg]",
  ];

  return (
    <div className="mx-auto w-full max-w-[380px] rounded-[50%_50%_10px_10px/84px_84px_10px_10px] border border-[rgba(201,166,107,0.7)] bg-[#1F130C] p-[5px] font-['Noto_Serif_TC','Songti_TC','PMingLiU',serif] text-sm font-medium text-[#EFE4DC] shadow-[0_6px_18px_rgba(0,0,0,0.65)]">
      <div className={`overflow-hidden rounded-[50%_50%_6px_6px/79px_79px_6px_6px] border border-[rgba(201,166,107,0.3)] transition-colors duration-300 ${windowTone}`}>
        <div aria-hidden="true" className="relative h-[56px] overflow-hidden border-b border-[rgba(201,166,107,0.4)]">
          {spokes.map((angle) => (
            <span key={angle} className={`absolute bottom-0 left-1/2 h-px w-[240px] origin-left bg-[rgba(201,166,107,0.3)] ${angle}`} />
          ))}
          <span className="absolute bottom-0 left-1/2 h-[38px] w-[76px] -translate-x-1/2 rounded-t-full border border-b-0 border-[rgba(201,166,107,0.3)]" />
          <span className="absolute bottom-0 left-1/2 h-[14px] w-[28px] -translate-x-1/2 rounded-t-full border border-b-0 border-[rgba(201,166,107,0.55)] bg-[#322018]" />
        </div>

        <div className="px-3 pb-2.5 pt-2 text-center">
          <div className="flex items-center justify-center gap-2 text-xs font-medium tracking-[0.12em] text-[#C9A66B]">
            <span aria-hidden="true" className="h-px w-7 bg-[rgba(201,166,107,0.6)]" />
            <span
              aria-hidden="true"
              className={isNight || isDusk
                ? "h-1.5 w-1.5 rounded-full bg-[#F1CF7D] shadow-[0_0_6px_#F1CF7D] animate-pulse motion-reduce:animate-none"
                : "h-1.5 w-1.5 rounded-full bg-[#F1CF7D]"}
            />
            <Clock className="h-3 w-3 shrink-0" />
            <span className="tabular-nums">{timeText}</span>
            <span className="text-[11px] text-[#A3928D]">· {periodLabel}</span>
            <span aria-hidden="true" className="h-px w-7 bg-[rgba(201,166,107,0.6)]" />
          </div>
          <p className="mt-1 flex items-start justify-center gap-1.5 text-[17px] font-bold leading-snug tracking-[0.12em] text-white">
            <MapPin className="mt-1 h-4 w-4 shrink-0 text-[#B0364E]" />
            <span className="min-w-0 break-words">{locText}</span>
          </p>
        </div>

        <div className="flex flex-col gap-2 px-2.5">
          <div className="flex items-center gap-2.5 border border-[rgba(176,54,78,0.35)] border-l-2 border-l-[#B0364E] bg-[rgba(20,12,8,0.6)] py-1.5 pl-2.5 pr-3">
            <span className="shrink-0 text-xs font-bold tracking-[0.2em] text-[#D0566E] [writing-mode:vertical-rl]">我</span>
            <div className="min-w-0 flex-1">
              <div className="flex items-start gap-2">
                <span className="flex h-[23px] w-[46px] shrink-0 items-center gap-1 whitespace-nowrap text-[11px] tracking-[0.1em] text-[#A3928D]">
                  <Shirt className="h-3 w-3 shrink-0" />
                  <span>衣著</span>
                </span>
                <span className="min-w-0 flex-1 break-words leading-relaxed">{myWear}</span>
              </div>
              <div className="flex items-start gap-2">
                <span className="flex h-[23px] w-[46px] shrink-0 items-center gap-1 whitespace-nowrap text-[11px] tracking-[0.1em] text-[#A3928D]">
                  <Footprints className="h-3 w-3 shrink-0" />
                  <span>動作</span>
                </span>
                <span className="min-w-0 flex-1 break-words leading-relaxed">{myAct}</span>
              </div>
            </div>
          </div>

          <div className="flex items-center gap-2.5 border border-[rgba(165,139,224,0.35)] border-l-2 border-l-[#A58BE0] bg-[rgba(20,12,8,0.6)] py-1.5 pl-2.5 pr-3">
            <span className="shrink-0 text-xs font-bold tracking-[0.2em] text-[#A58BE0] [writing-mode:vertical-rl]">櫆向</span>
            <div className="min-w-0 flex-1">
              <div className="flex items-start gap-2">
                <span className="flex h-[23px] w-[46px] shrink-0 items-center gap-1 whitespace-nowrap text-[11px] tracking-[0.1em] text-[#A3928D]">
                  <Shirt className="h-3 w-3 shrink-0" />
                  <span>衣著</span>
                </span>
                <span className="min-w-0 flex-1 break-words leading-relaxed">{kuiWear}</span>
              </div>
              <div className="flex items-start gap-2">
                <span className="flex h-[23px] w-[46px] shrink-0 items-center gap-1 whitespace-nowrap text-[11px] tracking-[0.1em] text-[#A3928D]">
                  <Footprints className="h-3 w-3 shrink-0" />
                  <span>動作</span>
                </span>
                <span className="min-w-0 flex-1 break-words leading-relaxed">{kuiAct}</span>
              </div>
            </div>
          </div>
        </div>

        <div className="px-3.5 pb-4 pt-3 text-center">
          <div className="mb-2 flex items-center justify-center gap-1.5 text-[11px] tracking-[0.3em] text-[#A3928D]">
            <MessageSquareQuote className="h-3.5 w-3.5 shrink-0 text-[#C9A66B]" />
            <span>他沒說出口的話</span>
          </div>
          <p className="inline-block max-w-full rotate-[-1.2deg] break-words border border-[rgba(201,166,107,0.4)] bg-[rgba(20,12,8,0.8)] px-4 py-1.5 text-[15px] font-semibold leading-relaxed text-white shadow-[0_6px_12px_-6px_rgba(0,0,0,0.8)]">
            {inner}
          </p>
        </div>
      </div>
    </div>
  );
}

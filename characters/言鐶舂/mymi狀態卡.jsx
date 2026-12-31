function CharacterStatus({ location = "嗨呀魚市場", time = "12月24日 18:20", myOutfit = "米色針織外套、牛仔褲", chunOutfit = "黑色襯衫敞著，裡面白色無袖", myAction = "提著一袋魚站在攤前", chunAction = "板著臉跟大嬸殺價", thought = "這囝仔晚餐不知道吃了沒。" }) {
  const clean = (v = "", fallback = "") => {
    const s = v === null || v === undefined ? "" : String(v).trim();
    return !s || /^[\s.…⋯。．·・]+$/.test(s) ? fallback : s;
  };
  const pick = (v, echo, fallback) => {
    const s = clean(v);
    return !s || echo.test(s) ? fallback : s;
  };
  const locText = pick(location, /^明確地點/, "未定");
  const timeText = pick(time, /MM|DD|HH/, "--月--日 --:--");
  const myWear = pick(myOutfit, /目前的穿著$/, "未提及");
  const chunWear = pick(chunOutfit, /目前的穿著$/, "未提及");
  const myAct = pick(myAction, /正在做的動作$/, "無動作");
  const chunAct = pick(chunAction, /正在做的動作$/, "無動作");
  const innerRaw = pick(thought, /此刻的內心想法$/, "");
  const innerCore = /^[「『（(*][^「『（(*」』）)]*[」』）)*]$/.test(innerRaw) ? innerRaw.slice(1, -1).trim() : innerRaw;
  const inner = innerCore || "（沉默不語）";

  const hourMatch = timeText.match(/(\d{1,2})\s*[:：]\s*\d{2}/);
  const rawHour = hourMatch ? Number(hourMatch[1]) : -1;
  const hour = rawHour >= 0 && rawHour < 12 && /下午|傍晚|晚上|晚間|pm/i.test(timeText) ? rawHour + 12 : rawHour;
  const hasHour = hour >= 0;
  const isNight = hasHour && (hour >= 19 || hour < 6);
  const isDusk = hasHour && hour >= 17 && hour < 19;
  const periodLabel = !hasHour ? "" : isNight ? "夜間" : isDusk ? "黃昏" : "日間";
  const headerTone = !hasHour
    ? "bg-gradient-to-r from-[#0F2A3A] via-[#13232D] to-[#16191E]"
    : isNight
      ? "bg-gradient-to-r from-[#07151D] via-[#0C1C26] to-[#16191E]"
      : isDusk
        ? "bg-gradient-to-r from-[#5B3A30] via-[#1D3340] to-[#16191E]"
        : "bg-gradient-to-r from-[#1C5068] via-[#143746] to-[#16191E]";

  return (
    <div className="mx-auto w-full max-w-[380px] rounded-xl border border-[#3B424D] bg-gradient-to-b from-[#23272F] to-[#121417] p-1.5 text-sm font-medium text-[#F4F1EA] shadow-[0_6px_18px_rgba(0,0,0,0.65)]">
      <div className="mb-1 flex items-center gap-2 px-1.5 pt-0.5 text-[11px] font-bold tracking-[0.2em] text-[#AEB2B9]">
        <span className="flex shrink-0 items-center gap-1">
          <svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round" className="h-3.5 w-3.5 shrink-0 text-[#F2A7A9]">
            <circle cx="14" cy="4" r="2" />
            <path d="M14 6v9.5a5 5 0 0 1-10 0V12l3.2 2.6" />
          </svg>
          <span>鐵鉤</span>
        </span>
        <span aria-hidden="true" className="h-1 flex-1 rounded-full bg-[repeating-linear-gradient(90deg,#4A5568_0px,#4A5568_7px,transparent_7px,transparent_10px)]" />
        <span className="shrink-0">大港</span>
      </div>

      <div className="overflow-hidden rounded-lg border border-[#2F353F] bg-[#16191E]">
        <div className={`relative border-b border-[#2C3440] px-3 py-2 ${headerTone}`}>
          <svg aria-hidden="true" viewBox="0 0 120 40" fill="none" strokeLinecap="round" strokeLinejoin="round" className="pointer-events-none absolute bottom-0 right-1 h-10 w-[120px]">
            <g stroke="#F4F1EA" strokeOpacity="0.2" strokeWidth="1.4">
              <path d="M118 20C104 10 84 9 70 14v12c14 5 34 4 48-6Z" />
              <path d="M112 16.5 99 6l-4 8.5M112 23.5 99 34l-4-8.500" />
              <path d="M70 15c-6-1-10 1-12 5 2 4 6 6 12 5" />
              <path d="M58 18c-14-4-24 0-36-4M58 20c-16 0-26 2-42 0M58 22c-14 4-24 0-36 4" />
            </g>
            <g stroke="#F2A7A9" strokeOpacity="0.45" strokeWidth="1.4">
              <path d="M58 19C40 10 22 13 6 8M58 21C40 30 22 27 6 32" />
              <path d="M6 8 2 6.500M6 32l-4 1.500" strokeWidth="3" />
            </g>
          </svg>
          <div className="relative flex flex-wrap items-center justify-between gap-2">
            <span className="flex items-center gap-1 text-xs text-[#C4C8D0]">
              <MapPin className="h-3.5 w-3.5 shrink-0 text-[#F2A7A9]" />
              <span>當前地點</span>
            </span>
            <span className="flex items-center gap-1.5 text-xs font-semibold tabular-nums text-[#F4F1EA]">
              <Clock className="h-3 w-3 shrink-0 text-[#F2A7A9]" />
              <span>{timeText}</span>
              {periodLabel ? <span className="text-[11px] font-medium text-[#C4C8D0]">· {periodLabel}</span> : null}
            </span>
          </div>
          <p className="relative mt-0.5 break-words font-['Noto_Serif_TC','Songti_TC','Hiragino_Mincho_ProN','PMingLiU',serif] text-[17px] font-bold leading-snug text-[#FFFDF8]">
            {locText}
          </p>
        </div>

        <div className="space-y-1.5 px-2.5 py-2">
          <div className="grid grid-cols-2 gap-2 border-b border-[#282D36] pb-1">
            <div className="flex min-w-0 items-center gap-1.5">
              <span aria-hidden="true" className="h-2 w-2 shrink-0 rounded-full border border-[#C4C8D0]" />
              <span className="text-xs font-bold text-[#C4C8D0]">我</span>
            </div>
            <div className="flex min-w-0 items-center gap-1.5">
              <span aria-hidden="true" className="h-2 w-2 shrink-0 rounded-full bg-[#F2A7A9]" />
              <span className="text-xs font-bold text-[#F2A7A9]">言鐶舂</span>
            </div>
          </div>

          <div className="grid grid-cols-2 gap-2">
            <div className="min-w-0 rounded border border-[#262B34] bg-[#1C2027] px-2 py-1.5">
              <p className="flex items-center gap-1 text-[11px] text-[#C4C8D0]">
                <Shirt className="h-3 w-3 shrink-0" />
                <span>當前衣著</span>
              </p>
              <p className="mt-0.5 break-words text-[13px] font-medium leading-snug text-[#F4F1EA]">
                {myWear}
              </p>
            </div>
            <div className="min-w-0 rounded border border-[#262B34] bg-[#1C2027] px-2 py-1.5">
              <p className="flex items-center gap-1 text-[11px] text-[#F2A7A9]">
                <Shirt className="h-3 w-3 shrink-0" />
                <span>當前衣著</span>
              </p>
              <p className="mt-0.5 break-words text-[13px] font-medium leading-snug text-[#F4F1EA]">
                {chunWear}
              </p>
            </div>
          </div>

          <div className="grid grid-cols-2 gap-2">
            <div className="min-w-0 rounded border border-[#262B34] bg-[#1C2027] px-2 py-1.5">
              <p className="flex items-center gap-1 text-[11px] text-[#C4C8D0]">
                <Footprints className="h-3 w-3 shrink-0" />
                <span>動作</span>
              </p>
              <p className="mt-0.5 break-words text-[13px] font-medium leading-snug text-[#F4F1EA]">
                {myAct}
              </p>
            </div>
            <div className="min-w-0 rounded border border-[#262B34] bg-[#1C2027] px-2 py-1.5">
              <p className="flex items-center gap-1 text-[11px] text-[#F2A7A9]">
                <Footprints className="h-3 w-3 shrink-0" />
                <span>動作</span>
              </p>
              <p className="mt-0.5 break-words text-[13px] font-medium leading-snug text-[#F4F1EA]">
                {chunAct}
              </p>
            </div>
          </div>
        </div>

        <div className="relative mx-2 mb-2 rounded-md border border-[#DDD6C9] border-l-4 border-l-[#F2A7A9] bg-[#F4F1EA] px-2.5 py-2 text-[#1B1D21] shadow-[inset_0_1px_0_#FFFDF8]">
          <svg aria-hidden="true" viewBox="0 0 36 20" fill="#1B1D21" stroke="#1B1D21" strokeWidth="2.6" strokeLinejoin="round" className="pointer-events-none absolute right-2 top-1 h-4 w-7">
            <path d="M26 3l1.500 3.500 4.500-1.500-2.500 3.500 3.500 2-4 .500 1 4-3.500-2.500-2.500 3.500-.500-4.500-4 1 2.500-3.500-3.500-2.500h4.500Z" />
            <circle cx="12" cy="5" r="0.7" />
            <circle cx="8" cy="12" r="0.3" />
            <circle cx="14" cy="16" r="0.5" />
            <circle cx="3" cy="7" r="0.2" />
          </svg>
          <div className="flex items-center gap-1.5 text-[11px] font-bold text-[#484D56]">
            <MessageSquareQuote className="h-3.5 w-3.5 shrink-0 text-[#A93848]" />
            <span>言鐶舂・內心想法</span>
          </div>
          <p className="mt-0.5 break-words text-sm font-semibold leading-snug text-[#1B1D21]">
            {inner}
          </p>
        </div>
      </div>
    </div>
  );
}

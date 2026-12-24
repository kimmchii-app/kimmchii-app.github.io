function CharacterStatus({ location = "", time = "", people = "", opt1 = "", hint1 = "", opt2 = "", hint2 = "", opt3 = "", hint3 = "", opt4 = "", hint4 = "" }) {
  const clean = (v = "", fallback = "") => {
    const s = v === null || v === undefined ? "" : String(v).trim();
    return s || fallback;
  };

  const options = [[opt1, hint1], [opt2, hint2], [opt3, hint3], [opt4, hint4]]
    .map(([o, h], i) => ({
      no: i + 1,
      text: clean(o).replace(/^\s*(?:選項\s*[一二三四1-4]\s*[：:.、．]?|[1-4]️?⃣|[1-4][.、．)）:：](?!\d)|[①-④])\s*/, ""),
      hint: clean(h).replace(/^[\s*（(]+|[\s*）)]+$/g, ""),
    }))
    .filter((o) => o.text);
  const showOptions = options.length > 0;
  const showStatus = !showOptions || clean(location) !== "" || clean(time) !== "" || clean(people) !== "";

  const locText = clean(location, "未定");
  const timeText = clean(time, "--月--日 --:--");
  const peopleList = clean(people)
    .replace(/[（(][^）)]*[）)]/g, "")
    .split(/[、，,／/；;\n]+/)
    .map((s) => s.trim())
    .filter((s) => s && s !== "深情更衣室" && !/^(?:無|沒有?)(?:其他)?人?$|^(?:none|null)$|^[-—–－]+$/i.test(s));

  const hourMatch = timeText.match(/(\d{1,2})\s*[:：]\s*\d{2}/);
  const rawHour = hourMatch ? Number(hourMatch[1]) : -1;
  const hour = rawHour >= 0 && rawHour < 12 && /下午|傍晚|晚上|晚間|pm/i.test(timeText) ? rawHour + 12 : rawHour;
  const hasHour = hour >= 0;
  const isNight = hasHour && (hour >= 19 || hour < 6);
  const isDusk = hasHour && hour >= 17 && hour < 19;
  const curtainShade = isNight
    ? "bg-gradient-to-b from-[rgba(20,10,14,0.72)] to-[rgba(20,10,14,0.86)]"
    : isDusk
      ? "bg-gradient-to-b from-[rgba(120,60,10,0.42)] to-[rgba(43,23,25,0.74)]"
      : "bg-gradient-to-b from-[rgba(43,23,25,0.3)] to-[rgba(43,23,25,0.66)]";
  const periodLabel = !hasHour ? "" : isNight ? "夜間" : isDusk ? "黃昏" : "日間";
  const tagTilt = ["rotate-[-2deg]", "rotate-[1.5deg]", "rotate-[-1deg]", "rotate-[2deg]"];
  const serif = "font-['Noto_Serif_TC','Songti_TC','Hiragino_Mincho_ProN','PMingLiU',serif]";

  return (
    <div className="mx-auto w-full max-w-[380px] overflow-hidden rounded-xl border border-[rgba(165,122,44,0.45)] bg-[#F4EEE2] text-sm font-medium text-[#2B1719] shadow-[0_6px_18px_rgba(0,0,0,0.45)]">
      {showStatus ? (
        <div>
          <div className="relative bg-[#B8323A] bg-[repeating-linear-gradient(90deg,#B8323A_0px,#B8323A_22px,#8A2330_22px,#8A2330_30px,#C9454B_30px,#C9454B_46px,#9F2B35_46px,#9F2B35_58px)] px-3 pb-3 pt-7 text-white">
            <span aria-hidden="true" className={`pointer-events-none absolute inset-0 ${curtainShade}`} />
            <span aria-hidden="true" className="pointer-events-none absolute inset-x-0 top-0 flex justify-around px-3 pt-0.5">
              <span className="h-3.5 w-3.5 rounded-full border-2 border-[#CAA55A]" />
              <span className="h-3.5 w-3.5 rounded-full border-2 border-[#CAA55A]" />
              <span className="h-3.5 w-3.5 rounded-full border-2 border-[#CAA55A]" />
              <span className="h-3.5 w-3.5 rounded-full border-2 border-[#CAA55A]" />
              <span className="h-3.5 w-3.5 rounded-full border-2 border-[#CAA55A]" />
              <span className="h-3.5 w-3.5 rounded-full border-2 border-[#CAA55A]" />
              <span className="h-3.5 w-3.5 rounded-full border-2 border-[#CAA55A]" />
            </span>
            <span aria-hidden="true" className="pointer-events-none absolute inset-x-0 top-1.5 h-1.5 bg-gradient-to-b from-[#E2C27A] to-[#8F6A2C] shadow-[0_3px_6px_rgba(0,0,0,0.45)]" />

            <div className="relative flex flex-wrap items-center justify-between gap-2">
              <span className="flex items-center gap-1 text-xs font-medium text-[#E2C27A]">
                <MapPin className="h-3.5 w-3.5 shrink-0" />
                <span>當前地點</span>
              </span>
              <span className="flex items-center gap-1.5 text-xs font-semibold tabular-nums text-white">
                <Clock className="h-3 w-3 shrink-0 text-[#E2C27A]" />
                <span>{timeText}</span>
                {periodLabel ? <span className="text-[11px] font-medium text-[#E9DCC0]">· {periodLabel}</span> : null}
              </span>
            </div>
            <p className={`relative mt-0.5 break-words text-[18px] font-bold leading-snug tracking-[0.06em] text-white drop-shadow-[0_2px_6px_rgba(0,0,0,0.7)] ${serif}`}>
              {locText}
            </p>
          </div>

          <div className="px-3 pb-2.5 pt-2">
            <p className="flex items-center gap-1 text-[11px] font-bold tracking-[0.14em] text-[#A57A2C]">
              <Footprints className="h-3.5 w-3.5 shrink-0" />
              <span>當前人物</span>
              <span aria-hidden="true" className="ml-1 h-px flex-1 bg-[rgba(165,122,44,0.4)]" />
            </p>
            {peopleList.length > 0 ? (
              <div className="mt-2 flex flex-wrap gap-x-2 gap-y-2.5">
                {peopleList.map((name, i) => (
                  <span key={`${i}-${name}`} className={`relative max-w-full break-words rounded-b-md rounded-t-[14px] border border-[rgba(165,122,44,0.45)] bg-[#FFFAF0] px-2.5 pb-1 pt-3.5 text-[13px] font-bold leading-snug shadow-[0_4px_8px_-4px_rgba(43,23,25,0.45)] ${tagTilt[i % 4]}`}>
                    <span aria-hidden="true" className="absolute left-1/2 top-1 h-2 w-2 -translate-x-1/2 rounded-full border-2 border-[#CAA55A] bg-[#F4EEE2]" />
                    {name}
                  </span>
                ))}
              </div>
            ) : (
              <p className="mt-1 text-[13px] text-[#7A6A66]">目前只有你一個人</p>
            )}
          </div>
        </div>
      ) : null}

      {showOptions ? (
        <div className={showStatus ? "px-3 pb-3" : "p-3"}>
          <div className="border-t-[3px] border-dashed border-[#B9B2A2] bg-white px-3 pb-2.5 pt-2.5 shadow-[0_10px_18px_-12px_rgba(43,23,25,0.6)]">
            <div className="flex flex-wrap items-center gap-x-2 gap-y-1 border-b border-[#2B1719] pb-2">
              <svg aria-hidden="true" viewBox="0 0 30 30" className="h-5 w-5 shrink-0" fill="none" stroke="#2B1719" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M3 9l3 15h18l3-15M3 12q6 5 12 0t12 0" /></svg>
              <svg aria-hidden="true" viewBox="0 0 30 30" className="h-5 w-5 shrink-0" fill="none" stroke="#2B1719" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M15 5l12 20H3z" /></svg>
              <svg aria-hidden="true" viewBox="0 0 30 30" className="h-5 w-5 shrink-0" fill="none" stroke="#2B1719" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><rect x="4" y="4" width="22" height="22" /><circle cx="15" cy="15" r="8" /></svg>
              <svg aria-hidden="true" viewBox="0 0 30 30" className="h-5 w-5 shrink-0" fill="none" stroke="#2B1719" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M3 23h24l-3-10H12q-7 0-9 10zM12 13V9h10" /></svg>
              <span className={`ml-auto whitespace-nowrap text-[13px] font-bold tracking-[0.14em] ${serif}`}>接下來，你想怎麼做</span>
            </div>

            <ol className="m-0 list-none p-0">
              {options.map((o) => (
                <li key={o.no} className="flex items-start gap-2.5 border-b border-[rgba(43,23,25,0.16)] py-2">
                  <span className="mt-px flex h-5 w-5 shrink-0 items-center justify-center rounded-full bg-[#B8323A] text-[11px] font-bold leading-none text-white">{o.no}</span>
                  <span className="min-w-0 flex-1">
                    <span className="block break-words text-sm font-bold leading-snug text-[#2B1719]">{o.text}</span>
                    {o.hint ? <span className="mt-0.5 block break-words text-xs italic leading-snug text-[#7A6A66]">{o.hint}</span> : null}
                  </span>
                </li>
              ))}
            </ol>

            <p className="mt-2 text-center text-[11px] tracking-[0.1em] text-[#7A6A66]">回覆數字，或自己寫下一步</p>
          </div>
        </div>
      ) : null}
    </div>
  );
}

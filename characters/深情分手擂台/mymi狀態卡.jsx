function CharacterStatus({ location = "", time = "", people = "", mood = "", opt1 = "", hint1 = "", opt2 = "", hint2 = "", opt3 = "", hint3 = "", opt4 = "", hint4 = "" }) {
  const clean = (v = "", fallback = "") => {
    const s = v === null || v === undefined ? "" : String(v).trim();
    return !s || /^[\s.…⋯。．·・]+$/.test(s) ? fallback : s;
  };
  const isNone = (s) => /^(?:無|沒有?)(?:其他)?人?$|^(?:none|null)$|^[-—–－]+$/i.test(s);

  const corners = [[opt1, hint1], [opt2, hint2], [opt3, hint3], [opt4, hint4]].map(([o, h], i) => ({
    no: i + 1,
    text: clean(o).replace(/^\s*(?:選項\s*[一二三四1-4]\s*[：:.、．]?|[1-4]️?⃣|[1-4][.、．)）:：](?!\d)|[①-④])\s*/, ""),
    hint: clean(h).replace(/^[\s*（(]+|[\s*）)]+$/g, ""),
  }));
  const showOptions = corners.some((c) => c.text);
  const showStatus = !showOptions || [location, time, people, mood].some((v) => clean(v) !== "");

  const locRaw = clean(location);
  const locText = !locRaw || /^明確地點/.test(locRaw) ? "未定" : locRaw;
  const timeRaw = clean(time);
  const timeText = !timeRaw || /MM|DD|HH/.test(timeRaw) ? "--月--日 --:--" : timeRaw;
  const peopleList = clean(people)
    .replace(/^目前在場的NPC.*$/, "")
    .replace(/[（(][^）)]*[）)]/g, "")
    .split(/[、，,／/；;\n]+/)
    .map((s) => s.trim())
    .filter((s) => s && !isNone(s) && !/^(?:深情分手擂台|你|我|玩家|使用者)$/i.test(s))
    .map((s) => {
      const m = s.match(/^(前任|前男友|前女友|前夫|前妻)(?!的)\s*[:：]?\s*(.*)$/);
      return m ? { ex: true, tag: m[1], name: m[2] } : { ex: false, tag: "", name: s };
    });
  const exCount = peopleList.filter((p) => p.ex).length;

  const moodRaw = clean(mood).replace(/^[\s「『“"'（(*]+|[\s」』”"'）)*。.!！]+$/g, "");
  const moodText = isNone(moodRaw) || /^當下的氣氛/.test(moodRaw) ? "" : moodRaw;
  const isClash = /修羅場/.test(moodText) || exCount >= 2;
  const moodShown = moodText || (exCount >= 2 ? "修羅場" : "");

  const frameTone = isClash ? "border-[#7D1522]" : "border-[#2B2B2F]";
  const cardTone = isClash
    ? "bg-[#CF2436] text-white shadow-[0_4px_10px_rgba(0,0,0,0.7)]"
    : "bg-[#EBE6DC] text-[#0B0B0D] shadow-[0_4px_10px_rgba(0,0,0,0.7)]";
  const cardLabelTone = isClash ? "text-[rgba(255,255,255,0.82)]" : "text-[#5E5A55]";
  const cellLayout = [
    "flex-col items-start pb-3 pl-2 pr-3 pt-2 text-left",
    "flex-col items-end pb-3 pl-3 pr-2 pt-2 text-right",
    "flex-col-reverse items-start pb-2 pl-2 pr-3 pt-3 text-left",
    "flex-col-reverse items-end pb-2 pl-3 pr-2 pt-3 text-right",
  ];
  const serif = "font-['Noto_Serif_TC','Songti_TC','Hiragino_Mincho_ProN','PMingLiU',serif]";

  return (
    <div className={`mx-auto w-full max-w-[380px] overflow-hidden rounded-xl border bg-[#0B0B0D] text-sm font-medium text-[#EBE6DC] shadow-[0_6px_18px_rgba(0,0,0,0.5)] ${frameTone}`}>
      {showStatus ? (
        <div className="relative px-3 pb-3 pt-2.5">
          <span aria-hidden="true" className="pointer-events-none absolute inset-0 bg-[radial-gradient(ellipse_at_50%_0%,rgba(235,230,220,0.24),rgba(235,230,220,0)_68%)]" />

          <div className="relative flex flex-wrap items-center justify-between gap-2">
            <span className="flex items-center gap-1 text-xs text-[#8F8B85]">
              <MapPin className="h-3.5 w-3.5 shrink-0" />
              <span>當前地點</span>
            </span>
            <span className="flex items-center gap-1.5 text-xs tabular-nums text-[#EBE6DC]">
              <Clock className="h-3 w-3 shrink-0 text-[#8F8B85]" />
              <span>{timeText}</span>
            </span>
          </div>

          <div className="relative mt-1 flex items-end justify-between gap-3">
            <p className={`min-w-0 flex-1 break-words text-[18px] font-bold leading-snug tracking-[0.04em] ${serif}`}>{locText}</p>
            {moodShown ? (
              <span className={`max-w-[46%] shrink-0 rotate-[3deg] rounded-[3px] px-2 pb-1 pt-0.5 text-center ${cardTone}`}>
                <span className={`block text-[10px] tracking-[0.2em] ${cardLabelTone}`}>氣氛</span>
                <span className={`block break-words text-[15px] font-bold leading-tight ${serif}`}>{moodShown}</span>
              </span>
            ) : null}
          </div>

          <span aria-hidden="true" className="relative -mx-3 mt-3 block h-[7px] bg-[repeating-linear-gradient(118deg,#CF2436_0px,#CF2436_5px,#7D1522_5px,#7D1522_10px)] shadow-[0_4px_7px_rgba(0,0,0,0.85),inset_0_-2px_2px_rgba(0,0,0,0.4)]" />

          <div className="relative mt-3 flex flex-wrap items-center gap-2">
            <span className="shrink-0 text-xs text-[#8F8B85]">場上</span>
            {peopleList.length > 0 ? (
              peopleList.map((p, i) =>
                p.ex ? (
                  <span key={`${i}-${p.name}`} className="flex max-w-full items-center gap-1.5 rounded-[4px] border border-[#CF2436] bg-[rgba(207,36,54,0.16)] px-2 py-0.5 text-[13px] font-bold">
                    <span className="shrink-0 text-[11px] font-medium text-[#F0A0A8]">{p.tag}</span>
                    {p.name ? <span className="min-w-0 break-words">{p.name}</span> : null}
                  </span>
                ) : (
                  <span key={`${i}-${p.name}`} className="max-w-full break-words rounded-[4px] border border-[#2B2B2F] bg-[#141416] px-2 py-0.5 text-[13px] font-bold">{p.name}</span>
                )
              )
            ) : (
              <span className="text-[13px] text-[#8F8B85]">對面的角落還空著</span>
            )}
          </div>
        </div>
      ) : null}

      {showOptions ? (
        <div className={showStatus ? "border-t border-[#2B2B2F] p-3" : "p-3"}>
          <div className="flex flex-wrap items-center gap-x-2 gap-y-1">
            <svg aria-hidden="true" viewBox="0 0 24 24" className="h-4 w-4 shrink-0">
              <circle cx="12" cy="12" r="10" fill="#CF2436" />
              <path d="M12 12.2c0-2 3-2 3 .1s-4 3.9-6.2 1.2.6-7.1 4.6-6.3 5.3 5.6 2.6 9.3" fill="none" stroke="#7D1522" strokeWidth="1.6" strokeLinecap="round" />
            </svg>
            <span className={`whitespace-nowrap text-[13px] font-bold tracking-[0.12em] ${serif}`}>擂台四個角，選一個走過去</span>
          </div>

          <div className="mt-2 rounded-md border-2 border-[#CF2436] p-1 shadow-[0_4px_10px_rgba(0,0,0,0.6)]">
            <div className="relative rounded-[3px] border border-[rgba(235,230,220,0.4)]">
              <div className="grid grid-cols-2 grid-rows-2 gap-px overflow-hidden rounded-[2px] bg-[#2B2B2F]">
                {corners.map((c, i) => (
                  <div key={c.no} className={`flex min-w-0 justify-between gap-1.5 bg-[#111113] ${cellLayout[i]}`}>
                    <span className={c.text ? "flex h-6 w-6 shrink-0 items-center justify-center rounded-[4px] bg-[#CF2436] text-[13px] font-bold tabular-nums text-white shadow-[0_2px_4px_rgba(0,0,0,0.6)]" : "flex h-6 w-6 shrink-0 items-center justify-center rounded-[4px] bg-[#2B2B2F] text-[13px] font-bold tabular-nums text-[#8F8B85]"}>{c.no}</span>
                    <span className="block w-full min-w-0">
                      <span className={c.text ? `block break-words text-[14px] font-bold leading-snug [text-wrap:balance] ${serif}` : "block text-[13px] text-[#5E5A55]"}>{c.text || "這個角落空著"}</span>
                      {c.text && c.hint ? <span className="mt-0.5 block break-words text-[11.5px] leading-snug text-[#8F8B85] [text-wrap:balance]">{c.hint}</span> : null}
                    </span>
                  </div>
                ))}
              </div>
              <span aria-hidden="true" className="pointer-events-none absolute inset-0 bg-[radial-gradient(circle_at_50%_50%,rgba(235,230,220,0.1),rgba(235,230,220,0)_62%)]" />
              <span aria-hidden="true" className="pointer-events-none absolute left-1/2 top-1/2 flex h-5 w-5 -translate-x-1/2 -translate-y-1/2 items-center justify-center rounded-full border border-[#2B2B2F] bg-[#0B0B0D]">
                <svg viewBox="0 0 24 24" className="h-3 w-3">
                  <circle cx="12" cy="12" r="10" fill="#CF2436" />
                  <path d="M12 12.2c0-2 3-2 3 .1s-4 3.9-6.2 1.2.6-7.1 4.6-6.3 5.3 5.6 2.6 9.3" fill="none" stroke="#7D1522" strokeWidth="1.6" strokeLinecap="round" />
                </svg>
              </span>
            </div>
          </div>
        </div>
      ) : null}
    </div>
  );
}

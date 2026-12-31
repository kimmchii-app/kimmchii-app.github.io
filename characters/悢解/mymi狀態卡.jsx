function DutyLog({ location = "悢解的黑色轎車後座", time = "10/24 23:42 星期五", thought = "別再為他喝成這樣了⋯⋯再多看他一眼，我就真的會不想守規矩。", myWear = "微皺的香檳色小禮服", hisWear = "黑色特製保全襯衫、對講機", myAct = "醉得半靠在座椅上喘息", hisAct = "摘下墨鏡，單手替你擦拭嘴角酒漬" }) {
  const safeText = (v = "") => {
    const s = String(v == null ? "" : v).trim();
    return s || "無";
  };
  const locText = safeText(location);
  const timeText = safeText(time);
  const mindText = safeText(thought);
  const uWear = safeText(myWear);
  const hWear = safeText(hisWear);
  const uAct = safeText(myAct);
  const hAct = safeText(hisAct);
  const probe = mindText + hAct;
  const isBreak = /出格|獨佔|規矩|不想放|佔有|失控|不想守|嫉妒/.test(probe);
  const isCare = !isBreak && /擦|護|抱|擋|外套|車上|別動|小心|疼|扶|溫柔|擔心/.test(probe);
  const modeLabel = isBreak ? "出格" : isCare ? "照看" : "執勤";

  const tone = isBreak
    ? {
        frame: "border-[rgba(238,111,129,0.5)]",
        glow: "bg-[radial-gradient(ellipse_at_0%_0%,rgba(238,111,129,0.28),rgba(238,111,129,0)_64%)]",
        chip: "border-[rgba(238,111,129,0.5)] bg-[rgba(238,111,129,0.16)] text-[#FBC0C8]",
        dot: "bg-[#EE6F81] shadow-[0_0_0_3px_rgba(238,111,129,0.25),0_0_10px_#EE6F81]",
        text: "text-[#F7A3AF]",
        box: "border-[rgba(238,111,129,0.42)] bg-[rgba(238,111,129,0.15)] text-[#F7A3AF]",
        line: "bg-gradient-to-r from-[#EE6F81] to-[#C4475A]",
        quote: "border-[#EE6F81] bg-[rgba(238,111,129,0.1)]",
        seg: ["bg-[#EE6F81]", "bg-[#EE6F81]", "bg-[#EE6F81]"],
      }
    : isCare
      ? {
          frame: "border-[#30333C]",
          glow: "bg-[radial-gradient(ellipse_at_0%_0%,rgba(228,197,106,0.2),rgba(228,197,106,0)_64%)]",
          chip: "border-[rgba(228,197,106,0.42)] bg-[rgba(228,197,106,0.13)] text-[#F1DDA0]",
          dot: "bg-[#E4C56A] shadow-[0_0_0_3px_rgba(228,197,106,0.22)]",
          text: "text-[#EBD186]",
          box: "border-[rgba(228,197,106,0.38)] bg-[rgba(228,197,106,0.12)] text-[#EBD186]",
          line: "bg-gradient-to-r from-[#E4C56A] to-[#B89520]",
          quote: "border-[#E4C56A] bg-[rgba(228,197,106,0.08)]",
          seg: ["bg-[#E4C56A]", "bg-[#E4C56A]", "bg-[#2D3038]"],
        }
      : {
          frame: "border-[#30333C]",
          glow: "bg-[radial-gradient(ellipse_at_0%_0%,rgba(127,169,204,0.2),rgba(127,169,204,0)_64%)]",
          chip: "border-[rgba(127,169,204,0.42)] bg-[rgba(127,169,204,0.13)] text-[#C2DAEE]",
          dot: "bg-[#7FA9CC] shadow-[0_0_0_3px_rgba(127,169,204,0.22)]",
          text: "text-[#A9C8E3]",
          box: "border-[rgba(127,169,204,0.38)] bg-[rgba(127,169,204,0.12)] text-[#A9C8E3]",
          line: "bg-gradient-to-r from-[#7FA9CC] to-[#46719A]",
          quote: "border-[#7FA9CC] bg-[rgba(127,169,204,0.08)]",
          seg: ["bg-[#7FA9CC]", "bg-[#2D3038]", "bg-[#2D3038]"],
        };
  const serif = "font-['Noto_Serif_TC','Songti_TC','Hiragino_Mincho_ProN','PMingLiU',serif]";
  const meTag = "mr-1 inline-flex h-[18px] w-[18px] items-center justify-center rounded-full bg-[#E9DCC0] align-middle text-[11px] font-extrabold leading-none text-[#2B261B]";
  const himTag = "mr-1 inline-flex h-[18px] w-[18px] items-center justify-center rounded-full bg-[#C4475A] align-middle text-[11px] font-extrabold leading-none text-white";

  return (
    <div className={`relative mx-auto w-full max-w-[380px] overflow-hidden rounded-2xl border bg-[#16171B] text-sm font-medium text-[#F2F2F5] shadow-[0_1px_3px_rgba(0,0,0,0.35),0_10px_28px_rgba(0,0,0,0.5)] ${tone.frame}`}>
      <div aria-hidden="true" className="flex gap-[3px]">
        <span className={`h-[3px] flex-1 ${tone.seg[0]}`} />
        <span className={`h-[3px] flex-1 ${tone.seg[1]}`} />
        <span className={`h-[3px] flex-1 ${tone.seg[2]}`} />
      </div>

      <div className="relative overflow-hidden px-2.5 pb-3 pt-2.5">
        <span aria-hidden="true" className="pointer-events-none absolute inset-0 bg-[radial-gradient(circle,rgba(255,255,255,0.1)_1px,transparent_1px)] bg-[length:14px_14px]" />
        <span aria-hidden="true" className="pointer-events-none absolute inset-0 bg-gradient-to-b from-[rgba(22,23,27,0.1)] via-[rgba(22,23,27,0.7)] to-[#16171B]" />
        <span aria-hidden="true" className={`pointer-events-none absolute inset-0 ${tone.glow}`} />
        <span aria-hidden="true" className={`pointer-events-none absolute -bottom-6 right-0 select-none text-[92px] font-black leading-none text-[rgba(255,255,255,0.045)] ${serif}`}>悢</span>

        <div className="relative flex flex-wrap items-center justify-between gap-x-2 gap-y-1.5">
          <div className={`flex min-w-0 items-center gap-1.5 rounded-lg border px-2 py-1 ${tone.chip}`}>
            <span aria-hidden="true" className={`h-2 w-2 shrink-0 rounded-full ${tone.dot}`} />
            <span className="truncate text-[11px] font-bold tracking-wide">蒼芎保鑣・{modeLabel}</span>
          </div>
          <div className="flex min-w-0 items-center gap-1 rounded-lg border border-[#30333C] bg-[rgba(31,33,39,0.85)] px-2 py-1 text-[11px] font-semibold text-[#D9DBE3]">
            <Clock className={`h-3 w-3 shrink-0 ${tone.text}`} />
            <span className="break-words tabular-nums">{timeText}</span>
          </div>
        </div>

        <div className="relative mt-3 flex items-start gap-2.5">
          <span className={`flex h-9 w-9 shrink-0 items-center justify-center rounded-[10px] border ${tone.box}`}>
            <MapPin className="h-4 w-4" />
          </span>
          <div className="min-w-0 flex-1">
            <p className="text-[11px] font-bold tracking-[0.08em] text-[#9FA2AF]">當前地點</p>
            <p className={`break-words text-[19px] font-black leading-snug text-white ${serif}`}>{locText}</p>
            <span aria-hidden="true" className={`mt-1.5 block h-[3px] w-12 rounded-sm ${tone.line}`} />
          </div>
        </div>
      </div>

      <div className="relative space-y-2 px-2.5 pb-2.5">
        <div className={`rounded-r-[10px] border-l-[3px] px-2.5 py-2 ${tone.quote}`}>
          <div className={`mb-0.5 flex items-center gap-1.5 text-[11px] font-bold ${tone.text}`}>
            <MessageSquare className="h-3 w-3 shrink-0" />
            <span>悢解的內心想法</span>
          </div>
          <p className="break-words text-sm font-medium leading-relaxed text-[#F2F2F5]">{mindText}</p>
        </div>

        <div className="rounded-xl border border-[#30333C] bg-[#1F2127] px-2.5 shadow-[inset_0_1px_0_rgba(255,255,255,0.04),0_1px_3px_rgba(0,0,0,0.3),0_4px_14px_rgba(0,0,0,0.25)]">
          <div className="py-2">
            <div className="mb-1 flex items-center gap-1.5 text-[11px] font-bold text-[#9FA2AF]">
              <Shirt className={`h-3 w-3 shrink-0 ${tone.text}`} />
              <span>當前衣著</span>
            </div>
            <div className="grid grid-cols-2 gap-x-2.5 gap-y-1 text-sm font-medium leading-snug">
              <div className="min-w-0">
                <span className={meTag}>我</span>
                <span className="break-words text-[#F2F2F5]">{uWear}</span>
              </div>
              <div className="min-w-0 border-l border-[#2D3038] pl-2.5">
                <span className={himTag}>悢</span>
                <span className="break-words text-[#F2F2F5]">{hWear}</span>
              </div>
            </div>
          </div>

          <div className="border-t border-[#2D3038] py-2">
            <div className="mb-1 flex items-center gap-1.5 text-[11px] font-bold text-[#9FA2AF]">
              <Activity className={`h-3 w-3 shrink-0 ${tone.text}`} />
              <span>當前動作</span>
            </div>
            <div className="grid grid-cols-2 gap-x-2.5 gap-y-1 text-sm font-medium leading-snug">
              <div className="min-w-0">
                <span className={meTag}>我</span>
                <span className="break-words text-[#F2F2F5]">{uAct}</span>
              </div>
              <div className="min-w-0 border-l border-[#2D3038] pl-2.5">
                <span className={himTag}>悢</span>
                <span className="break-words text-[#F2F2F5]">{hAct}</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

import React from "react";
import { AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig, spring } from "remotion";
import {
  BLUE, RED, BLUE_T, RED_T, YEL, INK, LIGHT, FONT, SERIF, clamp, usePop, Icon, Buddy, Emoji, outline, ease, interpolate,
} from "./parts";
import type { Episode, Quote } from "./data";

const Base: React.FC<{ children: React.ReactNode; bg?: string }> = ({ children, bg = INK }) => (
  <AbsoluteFill style={{ background: bg, overflow: "hidden" }}>
    <AbsoluteFill style={{ backgroundImage: "repeating-linear-gradient(0deg, rgba(255,255,255,0.025) 0 2px, transparent 2px 6px)" }} />
    {children}
  </AbsoluteFill>
);


/* 장면 배경 사진 (건물·장소 CC 사진만). 천천히 줌, 어둡게 */
const PhotoBg: React.FC<{ src?: string; tint?: string; credit?: string; dur?: number }> = ({ src, tint = "0,0,0", credit, dur = 120 }) => {
  const frame = useCurrentFrame();
  if (!src) return null;
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ opacity: 0.45 }}>
        <Img src={staticFile(src)} style={{ width: "100%", height: "100%", objectFit: "cover", scale: interpolate(frame, [0, dur], [1.0, 1.1], clamp) }} />
      </AbsoluteFill>
      <AbsoluteFill style={{ background: `linear-gradient(180deg, rgba(${tint},0.55), rgba(${tint},0.35) 45%, rgba(${tint},0.9))` }} />
      {credit ? <div style={{ position: "absolute", bottom: 175, width: "100%", textAlign: "center", color: "#bbb", fontSize: 22, fontFamily: FONT }}>{credit}</div> : null}
    </AbsoluteFill>
  );
};

/* 첫 화면 파랑·빨강 질문 밑 작은 글씨: 누가 한 말인지 */
const Who: React.FC<{ ep: Episode; side: "blue" | "red" }> = ({ ep, side }) => {
  const c = ep.cast?.find((x) => x.side === side);
  if (!c) return null;
  const txt = c.role ? `${c.name} ${c.role}` : c.name;
  return (
    <div style={{ position: "absolute", top: "100%", left: "50%", translate: "-50% 4px", whiteSpace: "nowrap", fontFamily: FONT, fontWeight: 700, fontSize: 28, color: "#fff", textShadow: outline(4) }}>
      {txt}
    </div>
  );
};

/* ---------------- HOOK ---------------- */
export const Hook: React.FC<{ ep: Episode }> = ({ ep }) => {
  const frame = useCurrentFrame();
  const h = ep.hook;
  const p1 = usePop(1, 8);
  const p2 = usePop(5, 8);
  const ps = usePop(16, 7);
  const pb = usePop(28, 9);
  const pr = usePop(34, 9);
  const split = interpolate(frame, [58, 70], [0, 260], { ...clamp, easing: ease });
  const buddyIn = interpolate(frame, [62, 72], [0, 1], clamp);
  const flash = interpolate(frame, [16, 19, 40], [0, 0.6, 0], clamp);
  return (
    <Base>
      {ep.photo ? (
        <AbsoluteFill style={{ opacity: 0.38 }}>
          <Img
            src={staticFile(ep.photo)}
            style={{ width: "100%", height: "100%", objectFit: "cover", scale: interpolate(frame, [0, 78], [1.12, 1.0], clamp) }}
          />
          <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(0,0,0,0.6), rgba(0,0,0,0.2) 40%, rgba(0,0,0,0.85))" }} />
        </AbsoluteFill>
      ) : null}
      <AbsoluteFill style={{ background: `rgba(190,15,25,${flash})` }} />
      <AbsoluteFill style={{ alignItems: "center" }}>
        <Emoji e={h.emoji} size={150} style={{ position: "absolute", top: 190, scale: p1 }} />
        <div style={{ position: "absolute", top: 380, width: "100%", textAlign: "center", fontFamily: SERIF, fontWeight: 900, fontSize: Math.min(104, Math.floor(1000 / h.line1.length)), color: "#fff", scale: p1, textShadow: outline(7) }}>
          {h.line1}
        </div>
        <div style={{ position: "absolute", top: 520, width: "100%", textAlign: "center", fontFamily: SERIF, fontWeight: 900, fontSize: Math.min(92, Math.floor(1000 / h.line2.length)), color: YEL, scale: p2, textShadow: outline(7) }}>
          {h.line2}
        </div>
        <div
          style={{
            position: "absolute",
            top: 700,
            left: "50%",
            translate: "-50% 0",
            whiteSpace: "nowrap",
            border: `8px solid ${RED_T}`,
            color: RED_T,
            background: "rgba(0,0,0,0.55)",
            fontFamily: FONT,
            fontWeight: 900,
            fontSize: Math.min(56, Math.floor(880 / h.stamp.length)),
            padding: "10px 26px",
            borderRadius: 14,
            scale: interpolate(ps, [0, 1], [2.6, 1]),
            opacity: ps,
          }}
        >
          {h.stamp}
        </div>
        <div style={{ position: "absolute", top: 860, width: "100%", textAlign: "center", fontFamily: FONT, fontWeight: 700, fontSize: 36, color: LIGHT, opacity: ps }}>
          {h.sub}
        </div>
        <div style={{ position: "absolute", top: 990, width: "100%", display: "flex", justifyContent: "center", gap: 34, fontFamily: FONT, fontWeight: 900, fontSize: 70 }}>
          <span style={{ color: BLUE_T, scale: pb, textShadow: outline(6), position: "relative" }}>
            {h.qBlue}
            <Who ep={ep} side="blue" />
          </span>
          <span style={{ color: LIGHT, scale: pb, textShadow: outline(6), padding: "0 18px" }}>vs</span>
          <span style={{ color: RED_T, scale: pr, textShadow: outline(6), position: "relative" }}>
            {h.qRed}
            <Who ep={ep} side="red" />
          </span>
        </div>
      </AbsoluteFill>
      {/* signature icon → splits into buddies */}
      <div style={{ position: "absolute", top: 1240, left: "50%", translate: "-50% 0", opacity: 1 - buddyIn }}>
        <Icon size={220} tilt={10 * Math.sin(frame * 0.2)} split={split} />
      </div>
      <div style={{ position: "absolute", top: 1230, left: 120, opacity: buddyIn, scale: buddyIn }}>
        <Buddy color={BLUE} size={250} mood="angry" facing={1} />
      </div>
      <div style={{ position: "absolute", top: 1230, right: 120, opacity: buddyIn, scale: buddyIn }}>
        <Buddy color={RED} size={250} mood="angry" facing={-1} seed={3} />
      </div>
    </Base>
  );
};

/* ---------------- FACTS ---------------- */
export const Facts: React.FC<{ ep: Episode }> = ({ ep }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (
    <Base>
      <PhotoBg src={ep.bg?.facts?.src} credit={ep.bg?.facts?.credit} />
      <div style={{ position: "absolute", top: 190, width: "100%", textAlign: "center", fontFamily: FONT, fontWeight: 900, fontSize: 64, color: YEL, scale: usePop(0, 10) }}>
        {ep.factsTitle}
      </div>
      {ep.facts.map((f, i) => {
        const k = spring({ frame: frame - 6 - i * 16, fps, config: { damping: 12, stiffness: 160 } });
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              top: 300 + i * 215,
              left: 60,
              right: 60,
              height: 190,
              borderRadius: 32,
              background: "#2C2C30",
              display: "flex",
              alignItems: "center",
              gap: 26,
              padding: "0 30px",
              translate: `${interpolate(k, [0, 1], [i % 2 ? 1100 : -1100, 0])}px 0px`,
              boxShadow: "0 10px 0 rgba(0,0,0,0.35)",
            }}
          >
            <Emoji e={f.emoji} size={100} />
            <div style={{ display: "flex", flexDirection: "column", gap: 8, minWidth: 0 }}>
              <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 38, color: LIGHT }}>{f.small}</div>
              <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: f.big.length > 18 ? 44 : 52, color: f.color ?? "#fff", lineHeight: 1.15 }}>{f.big}</div>
            </div>
          </div>
        );
      })}
      <div style={{ position: "absolute", top: 1250, left: 150 }}>
        <Buddy color={BLUE} size={210} mood={frame > 40 ? "shock" : "happy"} facing={1} />
      </div>
      <div style={{ position: "absolute", top: 1250, right: 150 }}>
        <Buddy color={RED} size={210} mood={frame > 56 ? "smug" : "happy"} facing={-1} seed={2} />
      </div>
    </Base>
  );
};

/* ---------------- SIDE (진보 / 보수) ---------------- */
const QCard: React.FC<{ q: Quote; color: string; at: number; idx: number }> = ({ q, color, at, idx }) => {
  const k = usePop(at, 200);
  return (
    <div
      style={{
        background: "#fff",
        borderRadius: 30,
        padding: "18px 30px 20px",
        boxShadow: "0 10px 0 rgba(0,0,0,0.3)",
        opacity: k,
        translate: `0px ${(1 - k) * 40}px`,
        position: "relative",
      }}
    >
      <div style={{ display: "inline-block", background: color, color: "#fff", fontFamily: FONT, fontWeight: 900, fontSize: 30, padding: "6px 18px", borderRadius: 24 }}>{q.who}</div>
      <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: Math.min(56, Math.floor(820 / Math.max(q.a.length, q.b.length, q.c?.length ?? 0))), color: INK, marginTop: 10, lineHeight: 1.22, whiteSpace: "nowrap" }}>
        {q.a}
        <br />
        {q.b}
        {q.c ? (
          <>
            <br />
            {q.c}
          </>
        ) : null}
      </div>
    </div>
  );
};

export const Side: React.FC<{ ep: Episode; left: boolean }> = ({ ep, left }) => {
  const frame = useCurrentFrame();
  const s = left ? ep.left : ep.right;
  const color = left ? BLUE : RED;
  const k = spring({ frame, fps: 30, config: { damping: 14, stiffness: 140 } });
  const talking = frame > 10 && frame < 110;
  return (
    <Base bg={left ? "#0E1A33" : "#2E0D10"}>
      <PhotoBg src={(left ? ep.bg?.left : ep.bg?.right)?.src} credit={(left ? ep.bg?.left : ep.bg?.right)?.credit} tint={left ? "8,20,48" : "48,8,12"} />
      <AbsoluteFill style={{ translate: `${interpolate(k, [0, 1], [left ? -1100 : 1100, 0])}px 0px` }}>
        <div style={{ position: "absolute", top: 170, left: 40, right: 40, background: color, borderRadius: 46, padding: "30px 40px 34px", display: "flex", flexDirection: "column", alignItems: "stretch", gap: 0 }}>
          <div style={{ textAlign: "center", fontFamily: SERIF, fontWeight: 900, fontSize: 86, color: "#fff", lineHeight: 1.2 }}>{s.title}</div>
          <div style={{ textAlign: "center", fontFamily: FONT, fontWeight: 700, fontSize: 38, color: "#fff", opacity: 0.92, marginTop: 6, marginBottom: 30 }}>{s.sub}</div>
          <div style={{ display: "flex", flexDirection: "column", gap: 26 }}>
            {s.quotes.map((q, i) => (
              <QCard key={i} q={q} color={color} at={6 + i * 3} idx={i} />
            ))}
          </div>
          <div style={{ textAlign: "center", fontFamily: FONT, fontWeight: 700, fontSize: 30, color: "#fff", opacity: 0.85, marginTop: 26 }}>따옴표 안은 실제 발언</div>
        </div>
      </AbsoluteFill>
      <div style={{ position: "absolute", top: 1290, [left ? "left" : "right"]: 90 } as React.CSSProperties}>
        <Buddy color={color} size={240} mood="angry" talking={talking} facing={left ? 1 : -1} seed={left ? 1 : 4} />
      </div>
      {/* shout lines */}
      {talking
        ? [0, 1, 2].map((i) => (
            <div
              key={i}
              style={{
                position: "absolute",
                top: 1340 + i * 50,
                [left ? "left" : "right"]: 400 + ((frame * 6 + i * 40) % 90),
                width: 70,
                height: 10,
                borderRadius: 6,
                background: YEL,
                rotate: `${(i - 1) * (left ? -18 : 18)}deg`,
                opacity: 0.85,
              } as React.CSSProperties}
            />
          ))
        : null}
    </Base>
  );
};

/* ---------------- CLASH ---------------- */
export const Clash: React.FC<{ ep: Episode }> = ({ ep }) => {
  const frame = useCurrentFrame();
  const c = ep.clash;
  const charge = interpolate(frame, [0, 10, 14, 26], [0, 1, 0.82, 0.86], { ...clamp, easing: ease });
  const vs = usePop(10, 6);
  return (
    <Base>
      <AbsoluteFill style={{ background: BLUE, clipPath: "polygon(0 0, 62% 0, 38% 100%, 0 100%)" }} />
      <AbsoluteFill style={{ background: RED, clipPath: "polygon(62% 0, 100% 0, 100% 100%, 38% 100%)" }} />
      <AbsoluteFill>
        <div style={{ position: "absolute", top: 190, width: "100%", textAlign: "center", fontFamily: SERIF, fontWeight: 900, fontSize: 74, color: "#fff", textShadow: outline(6) }}>{c.title}</div>
        <div style={{ position: "absolute", top: 400, left: 60, fontFamily: FONT, fontWeight: 900, fontSize: 96, color: "#fff", textShadow: outline(6) }}>{c.l}</div>
        <div style={{ position: "absolute", top: 400, right: 60, fontFamily: FONT, fontWeight: 900, fontSize: 96, color: "#fff", textShadow: outline(6) }}>{c.r}</div>
        <div style={{ position: "absolute", top: 560, left: 60, background: "#fff", color: BLUE, fontFamily: FONT, fontWeight: 900, fontSize: 46, padding: "10px 24px", borderRadius: 40 }}>{c.pl}</div>
        <div style={{ position: "absolute", top: 560, right: 60, background: "#fff", color: RED, fontFamily: FONT, fontWeight: 900, fontSize: 46, padding: "10px 24px", borderRadius: 40 }}>{c.pr}</div>
        <div style={{ position: "absolute", top: 820, width: "100%", textAlign: "center", fontFamily: SERIF, fontWeight: 900, fontSize: 230, color: YEL, scale: vs, textShadow: outline(10) }}>VS</div>
        <Emoji e="💥" size={150} style={{ position: "absolute", top: 1180, left: 465, scale: interpolate(frame, [10, 14, 30], [0, 1.3, 0.9], clamp), opacity: interpolate(frame, [10, 12], [0, 1], clamp) }} />
        <div style={{ position: "absolute", top: 1140, left: interpolate(charge, [0, 1], [40, 250]) }}>
          <Buddy color={BLUE} size={250} mood="angry" facing={1} />
        </div>
        <div style={{ position: "absolute", top: 1140, right: interpolate(charge, [0, 1], [40, 250]) }}>
          <Buddy color={RED} size={250} mood="angry" facing={-1} seed={5} />
        </div>
        <div style={{ position: "absolute", top: 1520, width: "100%", textAlign: "center", fontFamily: FONT, fontWeight: 900, fontSize: 40, color: YEL, textShadow: outline(5), opacity: interpolate(frame, [18, 24], [0, 1], clamp) }}>
          {c.foot}
        </div>
      </AbsoluteFill>
    </Base>
  );
};

/* ---------------- VOTE + LOOP ---------------- */
export const Vote: React.FC<{ ep: Episode }> = ({ ep }) => {
  const frame = useCurrentFrame();
  const back = interpolate(frame, [44, 62], [0, 1], { ...clamp, easing: ease });
  const p = usePop(2, 8);
  const fly = interpolate(frame, [14, 40], [0, 1], { ...clamp, easing: ease });
  return (
    <Base>
      <div style={{ position: "absolute", top: 200, width: "100%", textAlign: "center", fontFamily: SERIF, fontWeight: 900, fontSize: 92, color: "#fff", scale: p }}>누구 말이 맞아?</div>
      <div style={{ position: "absolute", top: 380, width: "100%", display: "flex", justifyContent: "center", gap: 50 }}>
        <div style={{ background: BLUE, color: "#fff", fontFamily: FONT, fontWeight: 900, fontSize: 64, padding: "18px 44px", borderRadius: 60, scale: usePop(6, 7) }}>1 파랑</div>
        <div style={{ background: RED, color: "#fff", fontFamily: FONT, fontWeight: 900, fontSize: 64, padding: "18px 44px", borderRadius: 60, scale: usePop(10, 7) }}>2 빨강</div>
      </div>
      <div style={{ position: "absolute", top: 600, width: "100%", textAlign: "center", fontFamily: FONT, fontWeight: 900, fontSize: 56, color: YEL, textShadow: outline(5), scale: usePop(12, 9) }}>
        {ep.cta}
      </div>
      <Emoji
        e="📨"
        size={130}
        style={{ position: "absolute", top: interpolate(fly, [0, 1], [1100, 760]), left: interpolate(fly, [0, 1], [-150, 820]), rotate: `${interpolate(fly, [0, 1], [-30, 20])}deg`, opacity: 1 - back }}
      />
      {/* buddies merge back into our icon → loop */}
      <div style={{ position: "absolute", top: 1150, left: interpolate(back, [0, 1], [130, 300]), opacity: 1 - back }}>
        <Buddy color={BLUE} size={250} mood="happy" talking={frame < 40} facing={1} />
      </div>
      <div style={{ position: "absolute", top: 1150, right: interpolate(back, [0, 1], [130, 300]), opacity: 1 - back }}>
        <Buddy color={RED} size={250} mood="happy" talking={frame < 40} facing={-1} seed={6} />
      </div>
      <div style={{ position: "absolute", top: 1240, left: "50%", translate: "-50% 0", opacity: back, scale: back }}>
        <Icon size={220} tilt={10 * Math.sin(frame * 0.2)} />
      </div>
    </Base>
  );
};

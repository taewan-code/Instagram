import React from "react";
import { Easing, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";

export const BLUE = "#2F64BE";
export const RED = "#C93A3F";
export const BLUE_T = "#6EA0F5";
export const RED_T = "#F56E73";
export const YEL = "#FFD23F";
export const INK = "#18181A";
export const LIGHT = "#D6D0C6";
export const FONT = "'Noto Sans CJK KR', 'Noto Sans KR', sans-serif";
export const SERIF = "'Noto Serif CJK KR', serif";

export const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

/** spring pop 0→1 starting at frame `at` */
export const usePop = (at: number, damping = 9) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return spring({ frame: frame - at, fps, config: { damping, stiffness: 180, mass: 0.6 } });
};

/** screen shake offset after `at` for `dur` frames */
export const shake = (frame: number, at: number, dur = 10, amp = 22) => {
  const t = frame - at;
  if (t < 0 || t > dur) return "0px 0px";
  const k = 1 - t / dur;
  return `${Math.sin(t * 2.7) * amp * k}px ${Math.cos(t * 3.3) * amp * k}px`;
};

/** Our signature: overlapping blue/red speech bubbles. */
export const Icon: React.FC<{ size: number; tilt?: number; split?: number }> = ({ size, tilt = 0, split = 0 }) => {
  const r = size / 2;
  const off = r * 0.62 + split;
  return (
    <svg width={size * 3} height={size * 2} viewBox={`${-size * 1.5} ${-size} ${size * 3} ${size * 2}`} style={{ overflow: "visible" }}>
      <defs>
        <clipPath id="lclip">
          <circle cx={-off} cy={tilt} r={r} />
        </clipPath>
      </defs>
      <circle cx={-off} cy={tilt} r={r} fill={BLUE} />
      <polygon points={`${-off - r * 0.55},${tilt + r * 0.7} ${-off - r * 0.9},${tilt + r * 1.2} ${-off - r * 0.15},${tilt + r * 0.93}`} fill={BLUE} />
      <circle cx={off} cy={-tilt} r={r} fill={RED} />
      <polygon points={`${off + r * 0.55},${-tilt + r * 0.7} ${off + r * 0.9},${-tilt + r * 1.2} ${off + r * 0.15},${-tilt + r * 0.93}`} fill={RED} />
      {split < r * 0.6 ? <circle cx={off} cy={-tilt} r={r} fill={LIGHT} clipPath="url(#lclip)" /> : null}
    </svg>
  );
};

type Mood = "happy" | "angry" | "shock" | "smug";

/** 파랑이 / 빨강이: our bubble characters with blinking eyes and a talking mouth */
export const Buddy: React.FC<{
  color: string;
  size: number;
  mood?: Mood;
  talking?: boolean;
  facing?: 1 | -1;
  seed?: number;
}> = ({ color, size, mood = "happy", talking = false, facing = 1, seed = 0 }) => {
  const frame = useCurrentFrame();
  const r = size / 2;
  const blink = (frame + seed * 37) % 75 < 4;
  const mouthOpen = talking ? 0.35 + 0.65 * Math.abs(Math.sin((frame + seed * 5) * 0.55)) : 0;
  const bob = Math.sin((frame + seed * 11) * 0.18) * r * 0.05;
  const ex = r * 0.32;
  const ey = -r * 0.12;
  const look = facing * r * 0.06;
  const brow = mood === "angry" ? 1 : mood === "smug" ? 0.4 : 0;
  return (
    <svg width={size * 1.4} height={size * 1.5} viewBox={`${-r * 1.4} ${-r * 1.4} ${r * 2.8} ${r * 3}`} style={{ overflow: "visible" }}>
      <g transform={`translate(0 ${bob})`}>
        <ellipse cx={0} cy={r * 1.12} rx={r * 0.8} ry={r * 0.12} fill="rgba(0,0,0,0.35)" />
        <circle cx={0} cy={0} r={r} fill={color} />
        <polygon points={`${facing * r * 0.55},${r * 0.7} ${facing * r * 0.95},${r * 1.2} ${facing * r * 0.15},${r * 0.93}`} fill={color} />
        <circle cx={-r * 0.35} cy={-r * 0.45} r={r * 0.16} fill="rgba(255,255,255,0.25)" />
        {[-1, 1].map((s) => (
          <g key={s}>
            {blink ? (
              <rect x={s * ex - r * 0.14 + look} y={ey - r * 0.02} width={r * 0.28} height={r * 0.05} rx={r * 0.03} fill="#111" />
            ) : (
              <>
                <ellipse cx={s * ex} cy={ey} rx={r * 0.16} ry={mood === "shock" ? r * 0.22 : r * 0.19} fill="#fff" />
                <circle cx={s * ex + look} cy={ey + r * 0.03} r={r * 0.085} fill="#111" />
              </>
            )}
            {brow > 0 ? (
              <line
                x1={s * ex - r * 0.18}
                y1={ey - r * 0.3 - s * facing * brow * r * 0.0}
                x2={s * ex + r * 0.18}
                y2={ey - r * 0.3 + (s === -1 ? 1 : -1) * -brow * r * 0.12}
                stroke="#111"
                strokeWidth={r * 0.07}
                strokeLinecap="round"
              />
            ) : null}
          </g>
        ))}
        {talking ? (
          <ellipse cx={look} cy={r * 0.35} rx={r * 0.2} ry={r * 0.04 + r * 0.16 * mouthOpen} fill="#3a0d10" />
        ) : mood === "shock" ? (
          <ellipse cx={0} cy={r * 0.36} rx={r * 0.1} ry={r * 0.13} fill="#3a0d10" />
        ) : mood === "angry" ? (
          <path d={`M ${-r * 0.2} ${r * 0.42} Q 0 ${r * 0.28} ${r * 0.2} ${r * 0.42}`} stroke="#111" strokeWidth={r * 0.06} fill="none" strokeLinecap="round" />
        ) : (
          <path d={`M ${-r * 0.2} ${r * 0.3} Q 0 ${r * 0.48} ${r * 0.2} ${r * 0.3}`} stroke="#111" strokeWidth={r * 0.06} fill="none" strokeLinecap="round" />
        )}
      </g>
    </svg>
  );
};

/** top progress bar + label + handle + asof */
export const Chrome: React.FC<{ label: string; handle: string; asof: string; total: number }> = ({ label, handle, asof, total }) => {
  const frame = useCurrentFrame();
  return (
    <>
      <div style={{ position: "absolute", left: 0, top: 0, height: 14, width: "100%", background: "#000" }} />
      <div style={{ position: "absolute", left: 0, top: 0, height: 14, width: `${(frame / total) * 100}%`, background: YEL }} />
      <div
        style={{
          position: "absolute",
          top: 66,
          left: "50%",
          translate: "-50% 0",
          border: "3px solid #fff",
          borderRadius: 40,
          padding: "6px 26px",
          color: "#fff",
          fontFamily: FONT,
          fontWeight: 700,
          fontSize: 36,
          whiteSpace: "nowrap",
        }}
      >
        {label}
      </div>
      <div style={{ position: "absolute", top: 80, right: 40, color: YEL, fontFamily: FONT, fontWeight: 700, fontSize: 26 }}>{asof}</div>
      <div
        style={{
          position: "absolute",
          bottom: 110,
          width: "100%",
          textAlign: "center",
          color: "#fff",
          fontFamily: FONT,
          fontWeight: 700,
          fontSize: 30,
          WebkitTextStroke: "0px",
          textShadow: "0 0 8px #000, 0 0 4px #000",
        }}
      >
        {handle}
      </div>
    </>
  );
};

export const Emoji: React.FC<{ e: string; size: number; style?: React.CSSProperties }> = ({ e, size, style }) => (
  <div style={{ fontSize: size, lineHeight: 1, fontFamily: "'Noto Color Emoji'", ...style }}>{e}</div>
);

export const outline = (w: number, c = "#000") =>
  Array.from({ length: 16 }, (_, i) => {
    const a = (i / 16) * Math.PI * 2;
    return `${(Math.cos(a) * w).toFixed(1)}px ${(Math.sin(a) * w).toFixed(1)}px 0 ${c}`;
  }).join(", ");

export const ease = Easing.bezier(0.16, 1, 0.3, 1);
export { interpolate };

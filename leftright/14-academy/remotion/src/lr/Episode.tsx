import React from "react";
import { AbsoluteFill, Sequence, staticFile } from "remotion";
import { Audio } from "@remotion/media";
import { Chrome } from "./parts";
import { Hook, Facts, Side, Clash, Vote } from "./scenes";
import type { Episode } from "./data";

export const FPS = 30;
export const SCENES = { hook: [0, 78], facts: [78, 198], left: [198, 318], right: [318, 438], clash: [438, 486], vote: [486, 558] } as const;
export const TOTAL = 558;

const SFX: [string, number, number][] = [
  ["popover-pop", 1, 0.8], ["boom", 16, 0.9], ["gavel", 17, 0.8], ["popover-pop", 28, 0.6], ["popover-pop", 34, 0.6], ["nav-forward", 60, 0.6],
  ["nav-forward", 78, 0.6], ["pop-bubble", 84, 0.5], ["pop-bubble", 100, 0.5], ["pop-bubble", 116, 0.5], ["pop-bubble", 132, 0.5],
  ["nav-forward", 198, 0.6], ["popover-pop", 204, 0.6], ["nav-back", 318, 0.6], ["popover-pop", 324, 0.6],
  ["boom", 448, 1.0], ["gavel", 449, 0.8], ["success-warm-chime", 488, 0.6], ["coin-collect", 500, 0.5], ["nav-forward", 530, 0.5], ["popover-pop", 548, 0.6],
];

const BLIPS: number[] = [];
for (const [a, b] of [[208, 300], [328, 420]]) for (let f = a; f < b; f += 7) BLIPS.push(f);

export const LREpisode: React.FC<{ ep: Episode }> = ({ ep }) => {
  const seq = (k: keyof typeof SCENES, el: React.ReactNode) => (
    <Sequence from={SCENES[k][0]} durationInFrames={SCENES[k][1] - SCENES[k][0]} name={k}>
      {el}
    </Sequence>
  );
  return (
    <AbsoluteFill style={{ background: "#18181A" }}>
      {seq("hook", <Hook ep={ep} />)}
      {seq("facts", <Facts ep={ep} />)}
      {seq("left", <Side ep={ep} left />)}
      {seq("right", <Side ep={ep} left={false} />)}
      {seq("clash", <Clash ep={ep} />)}
      {seq("vote", <Vote ep={ep} />)}
      <Chrome label={ep.label} handle={ep.handle} asof={ep.asof} total={TOTAL} />
      {ep.photoCredit ? (
        <Sequence from={0} durationInFrames={78}>
          <div style={{ position: "absolute", bottom: 160, width: "100%", textAlign: "center", color: "#aaa", fontSize: 22, fontFamily: "'Noto Sans CJK KR'" }}>{ep.photoCredit}</div>
        </Sequence>
      ) : null}
      {SFX.map(([n, f, v], i) => (
        <Sequence key={i} from={f} durationInFrames={45} layout="none">
          <Audio src={staticFile(`sfx/${n}.wav`)} volume={v} />
        </Sequence>
      ))}
      {BLIPS.map((f, i) => (
        <Sequence key={`b${i}`} from={f} durationInFrames={6} layout="none">
          <Audio src={staticFile("sfx/blip.wav")} volume={0.25} playbackRate={1 + (i % 3) * 0.12} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};

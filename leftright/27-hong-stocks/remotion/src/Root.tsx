import { Composition } from "remotion";
import { LREpisode, TOTAL, FPS } from "./lr/Episode";
import { ep19, ep09, ep14, ep20, ep21, ep22, ep23, ep24, ep25, ep26, ep27, ep28 } from "./lr/data";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="LR" component={LREpisode} durationInFrames={TOTAL} fps={FPS} width={1080} height={1920} defaultProps={{ ep: ep19 }} />
      <Composition id="LR09" component={LREpisode} durationInFrames={TOTAL} fps={FPS} width={1080} height={1920} defaultProps={{ ep: ep09 }} />
      <Composition id="LR14" component={LREpisode} durationInFrames={TOTAL} fps={FPS} width={1080} height={1920} defaultProps={{ ep: ep14 }} />
      <Composition id="LR20" component={LREpisode} durationInFrames={TOTAL} fps={FPS} width={1080} height={1920} defaultProps={{ ep: ep20 }} />
      <Composition id="LR21" component={LREpisode} durationInFrames={TOTAL} fps={FPS} width={1080} height={1920} defaultProps={{ ep: ep21 }} />
      <Composition id="LR22" component={LREpisode} durationInFrames={TOTAL} fps={FPS} width={1080} height={1920} defaultProps={{ ep: ep22 }} />
      <Composition id="LR23" component={LREpisode} durationInFrames={TOTAL} fps={FPS} width={1080} height={1920} defaultProps={{ ep: ep23 }} />
      <Composition id="LR24" component={LREpisode} durationInFrames={TOTAL} fps={FPS} width={1080} height={1920} defaultProps={{ ep: ep24 }} />
      <Composition id="LR25" component={LREpisode} durationInFrames={TOTAL} fps={FPS} width={1080} height={1920} defaultProps={{ ep: ep25 }} />
      <Composition id="LR26" component={LREpisode} durationInFrames={TOTAL} fps={FPS} width={1080} height={1920} defaultProps={{ ep: ep26 }} />
      <Composition id="LR27" component={LREpisode} durationInFrames={TOTAL} fps={FPS} width={1080} height={1920} defaultProps={{ ep: ep27 }} />
      <Composition id="LR28" component={LREpisode} durationInFrames={TOTAL} fps={FPS} width={1080} height={1920} defaultProps={{ ep: ep28 }} />
    </>
  );
};

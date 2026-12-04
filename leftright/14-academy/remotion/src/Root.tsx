import { Composition } from "remotion";
import { LREpisode, TOTAL, FPS } from "./lr/Episode";
import { ep19, ep09, ep14 } from "./lr/data";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="LR" component={LREpisode} durationInFrames={TOTAL} fps={FPS} width={1080} height={1920} defaultProps={{ ep: ep19 }} />
      <Composition id="LR09" component={LREpisode} durationInFrames={TOTAL} fps={FPS} width={1080} height={1920} defaultProps={{ ep: ep09 }} />
      <Composition id="LR14" component={LREpisode} durationInFrames={TOTAL} fps={FPS} width={1080} height={1920} defaultProps={{ ep: ep14 }} />
    </>
  );
};

import { Composition } from "remotion";
import { LREpisode, TOTAL, FPS } from "./lr/Episode";
import { ep19 } from "./lr/data";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="LR" component={LREpisode} durationInFrames={TOTAL} fps={FPS} width={1080} height={1920} defaultProps={{ ep: ep19 }} />
    </>
  );
};

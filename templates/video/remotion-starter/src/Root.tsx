import { Composition } from "remotion";
import { Showcase, VerticalShowcase } from "./compositions/Showcase";

export const RemotionRoot: React.FC = () => <>
  <Composition id="UDI-Landscape-Showcase" component={Showcase} durationInFrames={750} fps={30} width={1920} height={1080} />
  <Composition id="UDI-Vertical-Showcase" component={VerticalShowcase} durationInFrames={720} fps={30} width={1080} height={1920} />
</>;

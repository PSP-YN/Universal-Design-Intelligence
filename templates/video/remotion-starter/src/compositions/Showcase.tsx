import { AbsoluteFill, interpolate, Sequence, useCurrentFrame } from "remotion";
import { AnimatedTitle } from "../components/AnimatedTitle";
import { LowerThird } from "../components/LowerThird";
import { QuoteCard } from "../components/QuoteCard";
import { StatReveal } from "../components/StatReveal";
import { theme } from "../theme";

const Scene: React.FC<{ children: React.ReactNode; background?: string }> = ({ children, background = theme.colors.forest }) => {
  const frame = useCurrentFrame();
  const opacity = interpolate(frame, [0, 12, 138, 150], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return <AbsoluteFill style={{ background, opacity, padding: 96, justifyContent: "center", overflow: "hidden" }}>{children}</AbsoluteFill>;
};

export const Showcase: React.FC = () => <AbsoluteFill style={{ background: theme.colors.ink }}>
  <Sequence from={0} durationInFrames={150}><Scene><AnimatedTitle kicker="UDI / Motion system" title="Make the idea impossible to miss." subtitle="Reusable motion graphics for product stories, explainers and launches." /></Scene></Sequence>
  <Sequence from={150} durationInFrames={150}><Scene background={theme.colors.ink}><AnimatedTitle kicker="Speaker introduction" title="A clear voice." subtitle="Lower thirds establish who is speaking without competing with the message." /><div style={{ position: "absolute", left: 96, bottom: 170 }}><LowerThird name="Alex Morgan" role="Product design lead" /></div></Scene></Sequence>
  <Sequence from={300} durationInFrames={150}><Scene><StatReveal value="3×" label="Faster to understand the core idea" source="Replace with a verified study or product metric" /></Scene></Sequence>
  <Sequence from={450} durationInFrames={150}><Scene background={theme.colors.paper}><QuoteCard quote="Good motion clarifies what changed, why it matters and where to look next." attribution="UDI motion principle" /></Scene></Sequence>
  <Sequence from={600} durationInFrames={150}><Scene><AnimatedTitle kicker="Your next story" title="Show the work. Prove the outcome." subtitle="Replace all sample copy and metrics before publishing." /></Scene></Sequence>
</AbsoluteFill>;

export const VerticalShowcase: React.FC = () => <AbsoluteFill style={{ background: theme.colors.forest, padding: 72, justifyContent: "center" }}>
  <Sequence from={0} durationInFrames={180}><Scene><AnimatedTitle kicker="UDI / Motion system" title="Design with intent." subtitle="A reusable vertical story format." /></Scene></Sequence>
  <Sequence from={180} durationInFrames={180}><Scene background={theme.colors.ink}><StatReveal value="01" label="One idea per scene." /></Scene></Sequence>
  <Sequence from={360} durationInFrames={180}><Scene background={theme.colors.paper}><QuoteCard quote="Motion should make meaning easier to follow." attribution="UDI motion principle" /></Scene></Sequence>
  <Sequence from={540} durationInFrames={180}><Scene><AnimatedTitle kicker="Closing thought" title="Clarity is the effect." /></Scene></Sequence>
</AbsoluteFill>;

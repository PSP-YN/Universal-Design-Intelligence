import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { theme } from "../theme";

export const AnimatedTitle: React.FC<{ kicker?: string; title: string; subtitle?: string; accent?: string }> = ({ kicker, title, subtitle, accent = theme.colors.accent }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const enter = spring({ frame, fps, config: { damping: 18, stiffness: 110, mass: 0.8 } });
  const opacity = interpolate(frame, [0, 10], [0, 1], { extrapolateRight: "clamp" });
  return <div style={{ color: theme.colors.paper, fontFamily: theme.font.display, opacity, transform: `translateY(${interpolate(enter, [0, 1], [54, 0])}px)` }}>
    {kicker ? <div style={{ color: accent, fontSize: 26, fontWeight: 700, letterSpacing: 5, textTransform: "uppercase", marginBottom: 28 }}>{kicker}</div> : null}
    <div style={{ fontSize: "clamp(76px, 10vw, 142px)", lineHeight: 0.98, fontWeight: 800, letterSpacing: "-0.065em", maxWidth: 920 }}>{title}</div>
    {subtitle ? <div style={{ color: theme.colors.muted, fontSize: 34, lineHeight: 1.35, marginTop: 34, maxWidth: 780 }}>{subtitle}</div> : null}
  </div>;
};

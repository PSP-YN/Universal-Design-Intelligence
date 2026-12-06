import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { theme } from "../theme";

export const StatReveal: React.FC<{ value: string; label: string; source?: string }> = ({ value, label, source }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const scale = spring({ frame, fps, config: { damping: 15, stiffness: 100 } });
  const opacity = interpolate(frame, [0, 8], [0, 1], { extrapolateRight: "clamp" });
  return <div style={{ opacity, transform: `scale(${0.86 + scale * 0.14})`, color: theme.colors.paper, fontFamily: theme.font.display }}>
    <div style={{ color: theme.colors.accent, fontSize: 160, fontWeight: 850, letterSpacing: "-0.07em", lineHeight: 1 }}>{value}</div>
    <div style={{ fontSize: 38, fontWeight: 650, marginTop: 24 }}>{label}</div>
    {source ? <div style={{ color: theme.colors.muted, fontSize: 20, marginTop: 18 }}>Source: {source}</div> : null}
  </div>;
};

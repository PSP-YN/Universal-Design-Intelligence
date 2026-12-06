import { interpolate, useCurrentFrame } from "remotion";
import { theme } from "../theme";

export const QuoteCard: React.FC<{ quote: string; attribution: string }> = ({ quote, attribution }) => {
  const frame = useCurrentFrame();
  const opacity = interpolate(frame, [0, 12], [0, 1], { extrapolateRight: "clamp" });
  const y = interpolate(frame, [0, 18], [34, 0], { extrapolateRight: "clamp" });
  return <div style={{ opacity, transform: `translateY(${y}px)`, background: theme.colors.paper, color: theme.colors.ink, padding: 64, borderRadius: 20, maxWidth: 900, fontFamily: theme.font.display }}>
    <div style={{ color: theme.colors.accent, fontSize: 72, lineHeight: 0.6, fontWeight: 900 }}>“</div>
    <div style={{ fontSize: 54, fontWeight: 700, lineHeight: 1.14, letterSpacing: "-0.04em", marginTop: 24 }}>{quote}</div>
    <div style={{ fontSize: 24, fontWeight: 700, marginTop: 34, color: theme.colors.forest }}>{attribution}</div>
  </div>;
};

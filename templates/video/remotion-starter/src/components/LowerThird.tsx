import { interpolate, useCurrentFrame } from "remotion";
import { theme } from "../theme";

export const LowerThird: React.FC<{ name: string; role: string; accent?: string }> = ({ name, role, accent = theme.colors.accent }) => {
  const frame = useCurrentFrame();
  const x = interpolate(frame, [0, 14], [-680, 0], { extrapolateRight: "clamp" });
  const opacity = interpolate(frame, [0, 8, 14], [0, 1, 1], { extrapolateRight: "clamp" });
  return <div style={{ display: "flex", alignItems: "stretch", gap: 18, opacity, transform: `translateX(${x}px)`, fontFamily: theme.font.body }}>
    <div style={{ width: 9, background: accent, borderRadius: 8 }} />
    <div style={{ background: theme.colors.ink, color: theme.colors.white, padding: "20px 28px", minWidth: 420, borderRadius: 8 }}>
      <div style={{ fontSize: 34, fontWeight: 750 }}>{name}</div>
      <div style={{ color: theme.colors.muted, fontSize: 22, marginTop: 5 }}>{role}</div>
    </div>
  </div>;
};

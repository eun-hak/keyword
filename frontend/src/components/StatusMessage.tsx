interface StatusMessageProps {
  type: "success" | "error" | "info";
  message: string;
  detail?: string;
}

export default function StatusMessage({ type, message, detail }: StatusMessageProps) {
  const colors = {
    success: { bg: "#f0fdf4", border: "#86efac", text: "#166534" },
    error: { bg: "#fef2f2", border: "#fca5a5", text: "#991b1b" },
    info: { bg: "#eff6ff", border: "#93c5fd", text: "#1e40af" },
  };
  const c = colors[type];

  return (
    <div
      style={{
        padding: "12px 16px",
        borderRadius: 8,
        border: `1px solid ${c.border}`,
        backgroundColor: c.bg,
        color: c.text,
        marginBottom: 16,
        fontSize: 14,
      }}
    >
      <strong>{message}</strong>
      {detail && (
        <div style={{ marginTop: 4, fontSize: 13, opacity: 0.85 }}>{detail}</div>
      )}
    </div>
  );
}

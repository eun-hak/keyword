import { useState } from "react";
import type { KeywordIdeaItem } from "../types/keyword";

interface KeywordTableProps {
  items: KeywordIdeaItem[];
  totalIdeas: number;
  filteredCount: number;
}

export default function KeywordTable({
  items,
  totalIdeas,
  filteredCount,
}: KeywordTableProps) {
  const [expandedRow, setExpandedRow] = useState<number | null>(null);

  if (items.length === 0) {
    return (
      <div style={{ padding: 24, textAlign: "center", color: "#6b7280" }}>
        결과가 없습니다.
      </div>
    );
  }

  const recentActivity = (item: KeywordIdeaItem): string => {
    if (!item.monthly_searches.length) return "-";
    const sorted = [...item.monthly_searches].sort(
      (a, b) => b.year - a.year || b.month - a.month,
    );
    const recent3 = sorted.slice(0, 3);
    return recent3.map((m) => m.searches.toLocaleString()).join(" / ");
  };

  const competitionBadge = (comp: string) => {
    const colors: Record<string, { bg: string; text: string }> = {
      LOW: { bg: "#dcfce7", text: "#166534" },
      MEDIUM: { bg: "#fef9c3", text: "#854d0e" },
      HIGH: { bg: "#fee2e2", text: "#991b1b" },
    };
    const c = colors[comp] || { bg: "#f3f4f6", text: "#374151" };
    return (
      <span
        style={{
          padding: "2px 8px",
          borderRadius: 4,
          fontSize: 12,
          fontWeight: 600,
          backgroundColor: c.bg,
          color: c.text,
        }}
      >
        {comp}
      </span>
    );
  };

  return (
    <div>
      <div
        style={{
          marginBottom: 8,
          fontSize: 13,
          color: "#6b7280",
        }}
      >
        전체 {totalIdeas}개 중 {filteredCount}개 필터 통과
      </div>
      <div style={{ overflowX: "auto" }}>
        <table style={tableStyle}>
          <thead>
            <tr>
              <th style={thStyle}>#</th>
              <th style={{ ...thStyle, textAlign: "left" }}>키워드</th>
              <th style={thStyle}>월평균 검색량</th>
              <th style={thStyle}>경쟁도</th>
              <th style={thStyle}>최근 3개월</th>
            </tr>
          </thead>
          <tbody>
            {items.map((item, idx) => (
              <>
                <tr
                  key={item.keyword}
                  onClick={() =>
                    setExpandedRow(expandedRow === idx ? null : idx)
                  }
                  style={{
                    cursor: "pointer",
                    backgroundColor: idx % 2 === 0 ? "#fff" : "#f9fafb",
                  }}
                >
                  <td style={tdStyle}>{idx + 1}</td>
                  <td style={{ ...tdStyle, textAlign: "left", fontWeight: 500 }}>
                    {item.keyword}
                  </td>
                  <td style={tdStyle}>
                    {item.avg_monthly_searches.toLocaleString()}
                  </td>
                  <td style={tdStyle}>{competitionBadge(item.competition)}</td>
                  <td style={tdStyle}>{recentActivity(item)}</td>
                </tr>
                {expandedRow === idx && item.monthly_searches.length > 0 && (
                  <tr key={`${item.keyword}-detail`}>
                    <td colSpan={5} style={{ padding: "8px 16px", backgroundColor: "#f3f4f6" }}>
                      <div style={{ fontSize: 13, color: "#374151" }}>
                        <strong>월별 검색량:</strong>{" "}
                        {[...item.monthly_searches]
                          .sort((a, b) => a.year - b.year || a.month - b.month)
                          .map(
                            (m) =>
                              `${m.year}.${String(m.month).padStart(2, "0")}: ${m.searches.toLocaleString()}`,
                          )
                          .join("  |  ")}
                      </div>
                    </td>
                  </tr>
                )}
              </>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

const tableStyle: React.CSSProperties = {
  width: "100%",
  borderCollapse: "collapse",
  fontSize: 14,
};

const thStyle: React.CSSProperties = {
  padding: "10px 12px",
  borderBottom: "2px solid #e5e7eb",
  textAlign: "center",
  fontSize: 13,
  fontWeight: 600,
  color: "#374151",
  backgroundColor: "#f9fafb",
};

const tdStyle: React.CSSProperties = {
  padding: "10px 12px",
  borderBottom: "1px solid #e5e7eb",
  textAlign: "center",
  fontSize: 14,
};

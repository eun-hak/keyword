import { type ChangeEvent } from "react";

const COMPETITION_OPTIONS = ["LOW", "MEDIUM", "HIGH"] as const;

interface FilterPanelProps {
  includeWords: string;
  excludeWords: string;
  brandWords: string;
  minSearchVolume: number;
  allowedCompetitions: string[];
  onIncludeWordsChange: (v: string) => void;
  onExcludeWordsChange: (v: string) => void;
  onBrandWordsChange: (v: string) => void;
  onMinSearchVolumeChange: (v: number) => void;
  onAllowedCompetitionsChange: (v: string[]) => void;
}

export default function FilterPanel({
  includeWords,
  excludeWords,
  brandWords,
  minSearchVolume,
  allowedCompetitions,
  onIncludeWordsChange,
  onExcludeWordsChange,
  onBrandWordsChange,
  onMinSearchVolumeChange,
  onAllowedCompetitionsChange,
}: FilterPanelProps) {
  const handleCompetitionToggle = (level: string) => {
    if (allowedCompetitions.includes(level)) {
      onAllowedCompetitionsChange(allowedCompetitions.filter((c) => c !== level));
    } else {
      onAllowedCompetitionsChange([...allowedCompetitions, level]);
    }
  };

  return (
    <div style={panelStyle}>
      <h3 style={{ margin: "0 0 12px", fontSize: 15, color: "#374151" }}>
        필터 설정
      </h3>

      <div style={fieldRow}>
        <label style={labelStyle}>포함 키워드 (쉼표 구분)</label>
        <input
          style={inputStyle}
          value={includeWords}
          onChange={(e: ChangeEvent<HTMLInputElement>) =>
            onIncludeWordsChange(e.target.value)
          }
          placeholder="방법, 수수료, 후기"
        />
      </div>

      <div style={fieldRow}>
        <label style={labelStyle}>제외 키워드 (쉼표 구분)</label>
        <input
          style={inputStyle}
          value={excludeWords}
          onChange={(e: ChangeEvent<HTMLInputElement>) =>
            onExcludeWordsChange(e.target.value)
          }
          placeholder="뉴스, 실시간, 가격"
        />
      </div>

      <div style={fieldRow}>
        <label style={labelStyle}>브랜드 제외 (쉼표 구분)</label>
        <input
          style={inputStyle}
          value={brandWords}
          onChange={(e: ChangeEvent<HTMLInputElement>) =>
            onBrandWordsChange(e.target.value)
          }
          placeholder="업비트, 빗썸, 바이낸스"
        />
      </div>

      <div style={fieldRow}>
        <label style={labelStyle}>최소 월평균 검색량</label>
        <input
          type="number"
          style={{ ...inputStyle, width: 120 }}
          value={minSearchVolume}
          onChange={(e: ChangeEvent<HTMLInputElement>) =>
            onMinSearchVolumeChange(Number(e.target.value))
          }
          min={0}
        />
      </div>

      <div style={fieldRow}>
        <label style={labelStyle}>경쟁도</label>
        <div style={{ display: "flex", gap: 12 }}>
          {COMPETITION_OPTIONS.map((level) => (
            <label
              key={level}
              style={{ display: "flex", alignItems: "center", gap: 4, cursor: "pointer" }}
            >
              <input
                type="checkbox"
                checked={allowedCompetitions.includes(level)}
                onChange={() => handleCompetitionToggle(level)}
              />
              <span style={{ fontSize: 13 }}>{level}</span>
            </label>
          ))}
        </div>
      </div>
    </div>
  );
}

const panelStyle: React.CSSProperties = {
  padding: 16,
  border: "1px solid #e5e7eb",
  borderRadius: 8,
  backgroundColor: "#f9fafb",
  marginBottom: 16,
};

const fieldRow: React.CSSProperties = {
  marginBottom: 12,
};

const labelStyle: React.CSSProperties = {
  display: "block",
  marginBottom: 4,
  fontSize: 13,
  fontWeight: 500,
  color: "#4b5563",
};

const inputStyle: React.CSSProperties = {
  width: "100%",
  padding: "8px 10px",
  border: "1px solid #d1d5db",
  borderRadius: 6,
  fontSize: 14,
  boxSizing: "border-box",
};

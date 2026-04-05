import { type ChangeEvent, type FormEvent } from "react";

interface KeywordFormProps {
  seedKeywords: string;
  onSeedKeywordsChange: (v: string) => void;
  onSubmit: () => void;
  isLoading: boolean;
}

export default function KeywordForm({
  seedKeywords,
  onSeedKeywordsChange,
  onSubmit,
  isLoading,
}: KeywordFormProps) {
  const handleSubmit = (e: FormEvent) => {
    e.preventDefault();
    onSubmit();
  };

  return (
    <form onSubmit={handleSubmit} style={{ marginBottom: 16 }}>
      <label
        style={{
          display: "block",
          marginBottom: 6,
          fontSize: 14,
          fontWeight: 600,
          color: "#1f2937",
        }}
      >
        시드 키워드 (쉼표로 여러 개 입력)
      </label>
      <div style={{ display: "flex", gap: 8 }}>
        <input
          style={{
            flex: 1,
            padding: "10px 12px",
            border: "1px solid #d1d5db",
            borderRadius: 8,
            fontSize: 15,
          }}
          value={seedKeywords}
          onChange={(e: ChangeEvent<HTMLInputElement>) =>
            onSeedKeywordsChange(e.target.value)
          }
          placeholder="비트코인, 이더리움"
        />
        <button
          type="submit"
          disabled={isLoading || !seedKeywords.trim()}
          style={{
            padding: "10px 24px",
            backgroundColor: isLoading ? "#9ca3af" : "#2563eb",
            color: "#fff",
            border: "none",
            borderRadius: 8,
            fontSize: 14,
            fontWeight: 600,
            cursor: isLoading ? "not-allowed" : "pointer",
          }}
        >
          {isLoading ? "검색 중..." : "키워드 검색"}
        </button>
      </div>
    </form>
  );
}

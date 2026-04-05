import { useState } from "react";
import { useMutation } from "@tanstack/react-query";
import { searchKeywords, testGoogleAdsConnection } from "../api/keywords";
import KeywordForm from "../components/KeywordForm";
import FilterPanel from "../components/FilterPanel";
import KeywordTable from "../components/KeywordTable";
import StatusMessage from "../components/StatusMessage";
import type { KeywordSearchResponse } from "../types/keyword";

function parseCommaSeparated(input: string): string[] {
  return input
    .split(",")
    .map((s) => s.trim())
    .filter(Boolean);
}

export default function KeywordPage() {
  const [seedKeywords, setSeedKeywords] = useState("");
  const [includeWords, setIncludeWords] = useState("");
  const [excludeWords, setExcludeWords] = useState("");
  const [brandWords, setBrandWords] = useState("");
  const [minSearchVolume, setMinSearchVolume] = useState(100);
  const [allowedCompetitions, setAllowedCompetitions] = useState<string[]>([
    "LOW",
    "MEDIUM",
  ]);
  const [result, setResult] = useState<KeywordSearchResponse | null>(null);
  const [statusMsg, setStatusMsg] = useState<{
    type: "success" | "error" | "info";
    message: string;
    detail?: string;
  } | null>(null);

  const connectionTest = useMutation({
    mutationFn: testGoogleAdsConnection,
    onSuccess: (data) => {
      setStatusMsg({
        type: data.success ? "success" : "error",
        message: data.message,
        detail: data.detail || (data.customer_id ? `Customer ID: ${data.customer_id}` : undefined),
      });
    },
    onError: (err: Error) => {
      setStatusMsg({
        type: "error",
        message: "연결 테스트 실패",
        detail: err.message,
      });
    },
  });

  const searchMutation = useMutation({
    mutationFn: searchKeywords,
    onSuccess: (data) => {
      setResult(data);
      if (data.success) {
        setStatusMsg({
          type: "success",
          message: `전체 ${data.total_ideas}개 아이디어 중 ${data.filtered_count}개 키워드가 필터를 통과했습니다.`,
        });
      }
    },
    onError: (err: Error) => {
      setStatusMsg({
        type: "error",
        message: "키워드 검색 실패",
        detail: err.message,
      });
      setResult(null);
    },
  });

  const handleSearch = () => {
    const seeds = parseCommaSeparated(seedKeywords);
    if (seeds.length === 0) {
      setStatusMsg({
        type: "error",
        message: "시드 키워드를 1개 이상 입력해주세요.",
      });
      return;
    }
    setStatusMsg({ type: "info", message: "키워드 검색 중..." });
    searchMutation.mutate({
      seed_keywords: seeds,
      language_code: "ko",
      geo_target_country: "KR",
      include_words: parseCommaSeparated(includeWords),
      exclude_words: parseCommaSeparated(excludeWords),
      brand_words: parseCommaSeparated(brandWords),
      min_avg_monthly_searches: minSearchVolume,
      allowed_competitions: allowedCompetitions,
      recent_months_check: 3,
    });
  };

  return (
    <div style={containerStyle}>
      <header style={{ marginBottom: 24 }}>
        <h1 style={{ fontSize: 22, fontWeight: 700, color: "#111827", margin: 0 }}>
          키워드 자동화 도구
        </h1>
        <p style={{ fontSize: 14, color: "#6b7280", marginTop: 4 }}>
          Google Ads API 기반 키워드 아이디어 조회 및 필터링
        </p>
      </header>

      <div style={{ marginBottom: 16 }}>
        <button
          onClick={() => connectionTest.mutate()}
          disabled={connectionTest.isPending}
          style={{
            padding: "8px 16px",
            backgroundColor: connectionTest.isPending ? "#9ca3af" : "#059669",
            color: "#fff",
            border: "none",
            borderRadius: 6,
            fontSize: 13,
            fontWeight: 600,
            cursor: connectionTest.isPending ? "not-allowed" : "pointer",
          }}
        >
          {connectionTest.isPending ? "테스트 중..." : "Google Ads 연결 테스트"}
        </button>
      </div>

      {statusMsg && (
        <StatusMessage
          type={statusMsg.type}
          message={statusMsg.message}
          detail={statusMsg.detail}
        />
      )}

      <KeywordForm
        seedKeywords={seedKeywords}
        onSeedKeywordsChange={setSeedKeywords}
        onSubmit={handleSearch}
        isLoading={searchMutation.isPending}
      />

      <FilterPanel
        includeWords={includeWords}
        excludeWords={excludeWords}
        brandWords={brandWords}
        minSearchVolume={minSearchVolume}
        allowedCompetitions={allowedCompetitions}
        onIncludeWordsChange={setIncludeWords}
        onExcludeWordsChange={setExcludeWords}
        onBrandWordsChange={setBrandWords}
        onMinSearchVolumeChange={setMinSearchVolume}
        onAllowedCompetitionsChange={setAllowedCompetitions}
      />

      {result && result.success && (
        <KeywordTable
          items={result.items}
          totalIdeas={result.total_ideas}
          filteredCount={result.filtered_count}
        />
      )}
    </div>
  );
}

const containerStyle: React.CSSProperties = {
  maxWidth: 900,
  margin: "0 auto",
  padding: "32px 24px",
  fontFamily:
    '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
};

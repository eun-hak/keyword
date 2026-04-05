export interface KeywordMonthlySearch {
  year: number;
  month: number;
  searches: number;
}

export interface KeywordIdeaItem {
  keyword: string;
  avg_monthly_searches: number;
  competition: string;
  competition_index: number | null;
  monthly_searches: KeywordMonthlySearch[];
}

export interface KeywordSearchRequest {
  seed_keywords: string[];
  language_code: string;
  geo_target_country: string;
  include_words: string[];
  exclude_words: string[];
  brand_words: string[];
  min_avg_monthly_searches: number;
  allowed_competitions: string[];
  recent_months_check: number;
}

export interface KeywordSearchResponse {
  success: boolean;
  total_ideas: number;
  filtered_count: number;
  items: KeywordIdeaItem[];
}

export interface GoogleAdsTestResponse {
  success: boolean;
  message: string;
  customer_id?: string;
  detail?: string;
}

export interface ApiResponse {
  success: boolean;
  message: string;
  detail?: string;
}

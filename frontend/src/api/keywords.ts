import apiClient from "./client";
import type {
  ApiResponse,
  GoogleAdsTestResponse,
  KeywordSearchRequest,
  KeywordSearchResponse,
} from "../types/keyword";

export async function healthCheck(): Promise<ApiResponse> {
  const { data } = await apiClient.get<ApiResponse>("/health");
  return data;
}

export async function testGoogleAdsConnection(): Promise<GoogleAdsTestResponse> {
  const { data } = await apiClient.get<GoogleAdsTestResponse>("/google-ads/test");
  return data;
}

export async function searchKeywords(
  req: KeywordSearchRequest,
): Promise<KeywordSearchResponse> {
  const { data } = await apiClient.post<KeywordSearchResponse>(
    "/keywords/search",
    req,
  );
  return data;
}

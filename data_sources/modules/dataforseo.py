"""
DataForSEO API Integration

Fetches SERP data, competitor rankings, keyword research, and more.
"""

import os
import time
import requests
from typing import Dict, List, Optional, Any
from datetime import datetime
from urllib.parse import urlparse


class DataForSEO:
    """SEO provider client (SerpAPI/SearXNG)."""

    def __init__(self, login: Optional[str] = None, password: Optional[str] = None):
        """
        Initialize DataForSEO client

        Args:
            login: API login (defaults to env var)
            password: API password (defaults to env var)
        """
        self.serpapi_key = os.getenv("SERPAPI_API_KEY", "").strip()
        self.searxng_base_url = (
            os.getenv("SEARXNG_BASE_URL", "https://seaxng.soontech.click").strip().rstrip("/")
        )
        self.searxng_language = os.getenv("SEARXNG_LANGUAGE", "vi").strip() or "vi"
        self.searxng_safesearch = os.getenv("SEARXNG_SAFESEARCH", "0").strip() or "0"
        self.request_timeout = int(os.getenv("SEARXNG_TIMEOUT", "20"))
        self.rate_limit_per_second = float(os.getenv("SEARXNG_RATE_LIMIT", "1"))
        self.retry_attempts = int(os.getenv("SEO_PROVIDER_RETRIES", "2"))
        self._last_request_time = 0.0
        self.provider = (os.getenv("SEO_DATA_PROVIDER", "auto") or "auto").strip().lower()

        if self.provider == "auto":
            if self.serpapi_key:
                self.provider = "serpapi"
            elif self.searxng_base_url:
                self.provider = "searxng"
            else:
                raise ValueError(
                    "Set SERPAPI_API_KEY or SEARXNG_BASE_URL."
                )

        if self.provider == "dataforseo":
            raise ValueError(
                "dataforseo provider has been removed. Use SEO_DATA_PROVIDER=serpapi or searxng."
            )
        if self.provider == "serpapi" and not self.serpapi_key:
            raise ValueError("SERPAPI_API_KEY must be set when SEO_DATA_PROVIDER=serpapi")
        if self.provider == "searxng" and not self.searxng_base_url:
            raise ValueError("SEARXNG_BASE_URL must be set when SEO_DATA_PROVIDER=searxng")

        self.headers = {"Content-Type": "application/json"}

        self.session = requests.Session()
        self.session.headers.update(self.headers)

    def _throttle(self) -> None:
        """Apply simple client-side rate limiting across providers."""
        if self.rate_limit_per_second <= 0:
            return
        minimum_interval = 1.0 / self.rate_limit_per_second
        elapsed = time.monotonic() - self._last_request_time
        if elapsed < minimum_interval:
            time.sleep(minimum_interval - elapsed)
        self._last_request_time = time.monotonic()

    def _get_json(self, url: str, params: Dict[str, Any], timeout: int) -> Dict[str, Any]:
        """GET JSON with retries for transient request failures."""
        last_error: Optional[Exception] = None
        for attempt in range(self.retry_attempts + 1):
            self._throttle()
            try:
                response = self.session.get(url, params=params, timeout=timeout)
                response.raise_for_status()
                return response.json()
            except requests.RequestException as exc:
                last_error = exc
                if attempt >= self.retry_attempts:
                    break
                time.sleep(min(4, 2 ** attempt))
        raise requests.HTTPError(f"Request failed after retries: {last_error}") from last_error

    def _post(self, endpoint: str, data: List[Dict]) -> Dict:
        """Legacy helper retained for backward compatibility with tests."""
        raise requests.HTTPError(
            "DataForSEO API calls are disabled. Use SerpAPI or SearXNG providers."
        )

    def _serpapi_search(self, keyword: str, limit: int = 100) -> Dict[str, Any]:
        """Query SerpAPI Google organic results."""
        params = {
            "engine": "google",
            "q": keyword,
            "api_key": self.serpapi_key,
            "num": min(max(limit, 10), 100),
            "gl": "vn",
            "hl": "vi",
        }
        data = self._get_json("https://serpapi.com/search.json", params=params, timeout=60)
        if data.get("error"):
            raise requests.HTTPError(f"SerpAPI error: {data['error']}")
        return data

    def _searxng_search(self, keyword: str, limit: int = 100) -> Dict[str, Any]:
        """Query SearXNG and return raw JSON."""
        params = {
            "q": keyword,
            "format": "json",
            "language": self.searxng_language,
            "safesearch": self.searxng_safesearch,
        }
        data = self._get_json(
            f"{self.searxng_base_url}/search",
            params=params,
            timeout=self.request_timeout,
        )
        if isinstance(data.get("results"), list) and limit > 0:
            data["results"] = data["results"][:limit]
        return data

    def _first_task(self, response: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        tasks = response.get("tasks")
        if isinstance(tasks, list) and tasks:
            first = tasks[0]
            if isinstance(first, dict):
                return first
        return None

    def _first_result(self, task: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        result = task.get("result")
        if isinstance(result, list) and result:
            first = result[0]
            if isinstance(first, dict):
                return first
        return None

    def get_rankings(
        self,
        domain: str,
        keywords: List[str],
        location_code: int = 2840,  # USA
        language_code: str = "en",
    ) -> List[Dict[str, Any]]:
        """
        Get ranking positions for specific keywords

        Args:
            domain: Your domain (e.g., "castos.com")
            keywords: List of keywords to check
            location_code: DataForSEO location code (2840 = USA)
            language_code: Language code

        Returns:
            List of ranking data for each keyword
        """
        provider = getattr(self, "provider", "searxng")
        if provider in ("serpapi", "searxng"):
            results = []
            for keyword in keywords:
                serp = self.get_serp_data(keyword, limit=100)
                position = None
                url = None
                for row in serp.get("organic_results", []):
                    row_domain = row.get("domain") or ""
                    if not row_domain and row.get("url"):
                        row_domain = urlparse(row["url"]).netloc
                    if domain in row_domain:
                        position = row.get("position")
                        url = row.get("url")
                        break
                results.append(
                    {
                        "keyword": keyword,
                        "domain": domain,
                        "position": position,
                        "url": url,
                        "ranking": position is not None,
                        "search_volume": serp.get("search_volume"),
                        "cpc": serp.get("cpc"),
                    }
                )
            return results

        return []

    def get_serp_data(
        self, keyword: str, location_code: int = 2840, limit: int = 100
    ) -> Dict[str, Any]:
        """
        Get complete SERP data for a keyword

        Args:
            keyword: Search keyword
            location_code: DataForSEO location code
            limit: Number of results to return

        Returns:
            Dict with SERP data including all ranking pages
        """
        provider = getattr(self, "provider", "searxng")
        if provider == "serpapi":
            raw = self._serpapi_search(keyword, limit=limit)
            organic_results = []
            for item in raw.get("organic_results", [])[:limit]:
                link = item.get("link", "")
                domain = ""
                try:
                    domain = urlparse(link).netloc
                except Exception:
                    domain = ""
                organic_results.append(
                    {
                        "position": item.get("position"),
                        "url": link,
                        "domain": domain,
                        "title": item.get("title"),
                        "description": item.get("snippet"),
                        "breadcrumb": item.get("displayed_link"),
                    }
                )

            features = []
            if raw.get("answer_box"):
                features.append("answer_box")
            if raw.get("related_questions"):
                features.append("people_also_ask")
            if raw.get("local_results"):
                features.append("local_pack")
            if raw.get("inline_images"):
                features.append("images")

            return {
                "keyword": keyword,
                "search_volume": None,
                "cpc": None,
                "competition": None,
                "organic_results": organic_results,
                "features": list(set(features)),
                "total_results": len(organic_results),
            }
        if provider == "searxng":
            raw = self._searxng_search(keyword, limit=limit)
            organic_results = []
            for idx, item in enumerate(raw.get("results", []), start=1):
                link = item.get("url", "")
                domain = ""
                try:
                    domain = urlparse(link).netloc
                except Exception:
                    domain = ""
                organic_results.append(
                    {
                        "position": idx,
                        "url": link,
                        "domain": domain,
                        "title": item.get("title"),
                        "description": item.get("content"),
                        "breadcrumb": domain,
                    }
                )

            features = []
            if raw.get("answers"):
                features.append("answers")
            if raw.get("infoboxes"):
                features.append("infoboxes")
            if raw.get("suggestions"):
                features.append("suggestions")

            return {
                "keyword": keyword,
                "search_volume": None,
                "cpc": None,
                "competition": None,
                "organic_results": organic_results,
                "features": list(set(features)),
                "total_results": len(organic_results),
                "suggestions": raw.get("suggestions", []),
            }

        return {"error": f"Unsupported provider '{provider}'"}

    def analyze_competitor(
        self,
        competitor_domain: str,
        keywords: List[str],
        your_domain: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Analyze competitor rankings vs yours

        Args:
            competitor_domain: Competitor's domain
            keywords: Keywords to compare
            your_domain: Your domain (optional)

        Returns:
            Comparative ranking analysis
        """
        tasks = []
        provider = getattr(self, "provider", "searxng")
        if provider in ("serpapi", "searxng"):
            comparison = []
            for keyword in keywords:
                serp = self.get_serp_data(keyword, limit=100)
                competitor_pos = None
                your_pos = None
                for item in serp.get("organic_results", []):
                    rank = item.get("position")
                    domain_value = item.get("domain") or ""
                    if competitor_domain in domain_value and competitor_pos is None:
                        competitor_pos = rank
                    if your_domain and your_domain in domain_value and your_pos is None:
                        your_pos = rank

                gap = None
                if competitor_pos and your_pos:
                    gap = your_pos - competitor_pos
                elif competitor_pos and not your_pos:
                    gap = "Not ranking"

                comparison.append(
                    {
                        "keyword": keyword,
                        "competitor_position": competitor_pos,
                        "your_position": your_pos,
                        "gap": gap,
                        "opportunity": "high"
                        if competitor_pos and not your_pos
                        else "medium"
                        if isinstance(gap, (int, float)) and gap > 10
                        else "low",
                    }
                )
            return {
                "competitor": competitor_domain,
                "your_domain": your_domain,
                "comparison": comparison,
            }

        return {"competitor": competitor_domain, "your_domain": your_domain, "comparison": []}

    def get_keyword_ideas(
        self, seed_keyword: str, location_code: int = 2840, limit: int = 100
    ) -> List[Dict[str, Any]]:
        """
        Get related keyword ideas

        Args:
            seed_keyword: Starting keyword
            location_code: Location code
            limit: Number of ideas to return

        Returns:
            List of related keywords with search volume, difficulty
        """
        data = [
            {
                "keyword": seed_keyword,
                "location_code": location_code,
                "language_code": "en",
                "include_serp_info": True,
                "limit": limit,
            }
        ]
        provider = getattr(self, "provider", "searxng")
        if provider == "searxng":
            serp = self._searxng_search(seed_keyword, limit=limit)
            suggestions = serp.get("suggestions", [])
            return [
                {
                    "keyword": item,
                    "search_volume": None,
                    "cpc": None,
                    "competition": None,
                    "avg_position": None,
                }
                for item in suggestions
                if isinstance(item, str)
            ]
        if provider == "serpapi":
            return []

        return []

    def get_questions(
        self, keyword: str, location_code: int = 2840, limit: int = 50
    ) -> List[Dict[str, Any]]:
        """
        Get question-based queries related to keyword

        Args:
            keyword: Seed keyword
            location_code: Location code
            limit: Number of questions to return

        Returns:
            List of question queries
        """
        data = [
            {
                "keyword": keyword,
                "location_code": location_code,
                "language_code": "en",
                "limit": limit,
            }
        ]
        provider = getattr(self, "provider", "searxng")
        if provider == "searxng":
            suggestions = self._searxng_search(keyword, limit=limit).get("suggestions", [])
            return [
                {"question": item, "search_volume": None, "cpc": None}
                for item in suggestions
                if isinstance(item, str)
                and any(
                    item.lower().startswith(prefix)
                    for prefix in ("how", "what", "why", "when", "where", "who", "can", "should", "is", "are", "does")
                )
            ][:limit]
        if provider == "serpapi":
            return []

        return []

    def get_domain_metrics(self, domain: str) -> Dict[str, Any]:
        """
        Get domain overview metrics

        Args:
            domain: Domain to analyze

        Returns:
            Dict with domain metrics
        """
        return {}

    def get_domain_keywords(
        self,
        domain: str,
        position_max: int = 20,
        limit: int = 300,
        location_code: int = 2840,
        language_code: str = "en",
    ) -> List[Dict[str, Any]]:
        """
        Get keywords a domain ranks for.

        Returns:
            List of dicts: keyword, position, search_volume, cpc, competition
        """
        provider = getattr(self, "provider", "searxng")
        if provider in ("serpapi", "searxng"):
            # SerpAPI doesn't provide direct domain-ranked-keywords endpoint like DataForSEO Labs.
            return []

        return []

    def check_ranking_history(
        self, domain: str, keyword: str, months_back: int = 3
    ) -> List[Dict[str, Any]]:
        """
        Get ranking history for a keyword (requires historical data)

        Args:
            domain: Your domain
            keyword: Keyword to track
            months_back: Months of history

        Returns:
            List of historical rankings
        """
        # Note: This requires DataForSEO's ranking tracking to be set up
        # This is a simplified version - actual implementation may vary

        data = [
            {
                "target": domain,
                "keyword": keyword,
                "location_code": 2840,
                "language_code": "en",
            }
        ]

        try:
            response = self._post("/v3/serp/google/organic/ranking_history/live", data)

            if response["status_code"] == 20000:
                task = self._first_task(response)
                if task and task.get("status_code") == 20000:
                    result = self._first_result(task)
                    if result is not None:
                        return result.get("items", [])
        except:
            pass

        return []


# Example usage
if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv("data_sources/config/.env")

    dfs = DataForSEO()

    print("Checking rankings for Castos...")
    rankings = dfs.get_rankings(
        domain="castos.com",
        keywords=["podcast hosting", "podcast analytics", "private podcast"],
    )

    for rank in rankings:
        print(f"\nKeyword: {rank['keyword']}")
        print(f"Position: {rank['position'] or 'Not ranking'}")
        print(
            f"Search Volume: {rank['search_volume']:,}"
            if rank["search_volume"]
            else "Search Volume: N/A"
        )

    print("\n\nGetting SERP data for 'podcast monetization'...")
    serp = dfs.get_serp_data("podcast monetization")

    print(f"Search Volume: {serp['search_volume']:,}")
    print(f"SERP Features: {', '.join(serp['features'])}")
    print(f"\nTop 10 Results:")
    for result in serp["organic_results"][:10]:
        print(f"{result['position']}. {result['domain']}")
        print(f"   {result['url']}")

    print("\n\nRelated questions for 'podcast monetization':")
    questions = dfs.get_questions("podcast monetization")
    for q in questions[:10]:
        print(f"- {q['question']}")
        print(
            f"  Volume: {q['search_volume']:,}"
            if q["search_volume"]
            else "  Volume: N/A"
        )

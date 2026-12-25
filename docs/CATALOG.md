# Nexscope Marketing API Catalog

[Back To The README](../README.md) · [Request Schemas](../catalog.json) · [Example Bodies](../examples/requests.json)

**519 operations** indexed on 2026-12-25. Select an operation for its current parameters, response schema, and credit terms.

[Keyword Research (15)](#marketing-keywords) · [Keywords Trends (16)](#keywords-trends) · [Search Results (SERP) (17)](#marketing-serp) · [Search Results Rankings (155)](#search-results-rankings) · [Competitors & Traffic (13)](#marketing-competitors) · [Competitors Traffic (1)](#competitors-traffic) · [Website & On-Page SEO (20)](#marketing-pages) · [Pages Websites (232)](#pages-websites) · [Backlinks & Authority (15)](#marketing-backlinks) · [Backlinks Authority (5)](#backlinks-authority) · [AI Visibility (13)](#marketing-ai-search) · [Ad Intelligence (6)](#marketing-ads) · [Reviews & Reputation (11)](#marketing-reputation)

Required fields are listed at the top level. See the linked documentation for alternative inputs, nested fields, and follow-up tasks.

<a id="marketing-keywords"></a>

## Keyword Research

This section lists 15 operations. See [Keywords Trends](#keywords-trends) for 16 related operations.

| Operation | Required Fields |
| --- | --- |
| [Category Keywords](https://www.nexscope.ai/api-docs/seo-category-keywords?co-from=github-marketing-api) | `categoryIds` |
| [Category-based Keyword Ideas](https://www.nexscope.ai/api-docs/seo-keyword-ideas?co-from=github-marketing-api) | `keywords`, `language`, `market` |
| [Clickstream Country Search Volume Distribution](https://www.nexscope.ai/api-docs/seo-search-volume-country-distribution?co-from=github-marketing-api) | `keywords` |
| [Clickstream Search Volume](https://www.nexscope.ai/api-docs/seo-clickstream-search-volume?co-from=github-marketing-api) | `keywords` |
| [Google Search Autocomplete](https://www.nexscope.ai/api-docs/seo-search-autocomplete?co-from=github-marketing-api) | `keyword` |
| [High Search Volume Database Keywords](https://www.nexscope.ai/api-docs/seo-top-searches?co-from=github-marketing-api) | See input rules |
| [Keyword Categories](https://www.nexscope.ai/api-docs/seo-keyword-categories?co-from=github-marketing-api) | `keywords`, `language` |
| [Keyword Historical Profile Snapshots](https://www.nexscope.ai/api-docs/seo-keyword-history?co-from=github-marketing-api) | `keywords`, `fromMonth`, `toMonth` |
| [Keyword Intent](https://www.nexscope.ai/api-docs/seo-keyword-intent?co-from=github-marketing-api) | `keywords`, `language` |
| [Keyword Interest by Demographic](https://www.nexscope.ai/api-docs/seo-keyword-interest-demographics?co-from=github-marketing-api) | `keywords`, `dateFrom`, `dateTo` |
| [Keyword Interest by Region](https://www.nexscope.ai/api-docs/seo-keyword-interest-regions?co-from=github-marketing-api) | `keywords`, `dateFrom`, `dateTo` |
| [Keyword Interest History](https://www.nexscope.ai/api-docs/seo-keyword-interest-history?co-from=github-marketing-api) | `keywords`, `dateFrom`, `dateTo` |
| [SEO Keyword Expansion](https://www.nexscope.ai/api-docs/seo-keyword-expand?co-from=github-marketing-api) | `market`, `language`, `keyword` |
| [SEO Keyword Metrics](https://www.nexscope.ai/api-docs/seo-keyword-metrics?co-from=github-marketing-api) | `market`, `language`, `keywords` |
| [Site Category Related Keywords](https://www.nexscope.ai/api-docs/seo-site-keywords?co-from=github-marketing-api) | `target` |

[Back To Catalog](#nexscope-marketing-api-catalog)

<a id="keywords-trends"></a>

## Keywords Trends

| Operation | Required Fields |
| --- | --- |
| [Amazon Product Keyword Intersections API](https://www.nexscope.ai/api-docs/seo-dfs-amazon-keyword-intersections?co-from=github-marketing-api) | `asins`, `location_code`, `language_code` |
| [Amazon Related Keywords API](https://www.nexscope.ai/api-docs/seo-dfs-amazon-related-keywords?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Amazon Search Volume API](https://www.nexscope.ai/api-docs/seo-dfs-amazon-search-volume?co-from=github-marketing-api) | `keywords`, `location_code`, `language_code` |
| [Bing Keyword Performance Live API](https://www.nexscope.ai/api-docs/seo-dfs-bing-keyword-performance-live?co-from=github-marketing-api) | `keywords`, `location_code`, `language_code` |
| [Bing Keyword Suggestions For Url Live API](https://www.nexscope.ai/api-docs/seo-dfs-bing-keyword-suggestions-for-url-live?co-from=github-marketing-api) | `target`, `language_code` |
| [Bing Keywords For Keywords Live API](https://www.nexscope.ai/api-docs/seo-dfs-bing-keywords-for-keywords-live?co-from=github-marketing-api) | `keywords`, `location_code`, `language_code` |
| [Bing Keywords For Site Live API](https://www.nexscope.ai/api-docs/seo-dfs-bing-keywords-for-site-live?co-from=github-marketing-api) | `target`, `location_code`, `language_code` |
| [Bing Search Volume API](https://www.nexscope.ai/api-docs/seo-bing-search-volume?co-from=github-marketing-api) | `keywords`, `locationCode`, `languageCode` |
| [Bing Volume History Live API](https://www.nexscope.ai/api-docs/seo-dfs-bing-volume-history-live?co-from=github-marketing-api) | `keywords`, `location_code`, `language_code` |
| [Clickstream Keyword Search Volume API](https://www.nexscope.ai/api-docs/seo-dfs-clickstream-keyword-search-volume?co-from=github-marketing-api) | `keywords`, `location_code`, `language_code` |
| [Google Ads Keywords For Keywords Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-ads-keywords-for-keywords-live?co-from=github-marketing-api) | `keywords` |
| [Google Ads Keywords For Site Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-ads-keywords-for-site-live?co-from=github-marketing-api) | `target` |
| [Google Ads Search Volume API](https://www.nexscope.ai/api-docs/seo-google-ads-search-volume?co-from=github-marketing-api) | `keywords` |
| [Google Bulk Keyword Difficulty Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-bulk-keyword-difficulty-live?co-from=github-marketing-api) | `keywords`, `location_code`, `language_code` |
| [Google Trends Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-trends-live?co-from=github-marketing-api) | `keywords` |
| [Merged Trends Live API](https://www.nexscope.ai/api-docs/seo-dfs-merged-trends-live?co-from=github-marketing-api) | `keywords` |

[Back To Catalog](#nexscope-marketing-api-catalog)

<a id="marketing-serp"></a>

## Search Results (SERP)

This section lists 17 operations. See [Search Results Rankings](#search-results-rankings) for 155 related operations.

| Operation | Required Fields |
| --- | --- |
| [Baidu Organic Search Results](https://www.nexscope.ai/api-docs/seo-baidu-serp?co-from=github-marketing-api) | `keyword` |
| [Bing Organic Search Results](https://www.nexscope.ai/api-docs/seo-bing-serp?co-from=github-marketing-api) | `keyword` |
| [Google Image Search Results](https://www.nexscope.ai/api-docs/seo-google-image-results?co-from=github-marketing-api) | `keyword` |
| [Google Local Finder Results](https://www.nexscope.ai/api-docs/seo-google-local-finder-results?co-from=github-marketing-api) | `keyword` |
| [Google Maps Search Results](https://www.nexscope.ai/api-docs/seo-google-maps-results?co-from=github-marketing-api) | `keyword` |
| [Google News Search Results](https://www.nexscope.ai/api-docs/seo-google-news-results?co-from=github-marketing-api) | `keyword` |
| [Historical Organic SERP Snapshots](https://www.nexscope.ai/api-docs/seo-historical-serps?co-from=github-marketing-api) | `keyword`, `dateFrom`, `dateTo` |
| [Naver Organic Search Results](https://www.nexscope.ai/api-docs/seo-naver-serp?co-from=github-marketing-api) | `keyword` |
| [Reverse Image Search Results](https://www.nexscope.ai/api-docs/seo-reverse-image-results?co-from=github-marketing-api) | `imageUrl` |
| [SEO SERP](https://www.nexscope.ai/api-docs/seo-serp?co-from=github-marketing-api) | `market`, `language`, `keyword` |
| [SERP AI Summary](https://www.nexscope.ai/api-docs/seo-serp-ai-summary?co-from=github-marketing-api) | See input rules |
| [Serp Screenshot Evidence](https://www.nexscope.ai/api-docs/serp-screenshot-evidence?co-from=github-marketing-api) | `task_id` |
| [Seznam Organic Search Results](https://www.nexscope.ai/api-docs/seo-seznam-serp?co-from=github-marketing-api) | `keyword` |
| [Shopping Product Details](https://www.nexscope.ai/api-docs/seo-shopping-product-details?co-from=github-marketing-api) | `task_id`, `productRef` |
| [Shopping Products](https://www.nexscope.ai/api-docs/seo-shopping-products?co-from=github-marketing-api) | `keyword` |
| [Shopping Seller Offers](https://www.nexscope.ai/api-docs/seo-shopping-seller-offers?co-from=github-marketing-api) | `task_id`, `productRef` |
| [Yahoo Organic Search Results](https://www.nexscope.ai/api-docs/seo-yahoo-serp?co-from=github-marketing-api) | `keyword` |

[Back To Catalog](#nexscope-marketing-api-catalog)

<a id="search-results-rankings"></a>

## Search Results Rankings

| Operation | Required Fields |
| --- | --- |
| [Amazon Asin Advanced Live API](https://www.nexscope.ai/api-docs/seo-dfs-amazon-asin-advanced-live?co-from=github-marketing-api) | `asin`, `location_code`, `language_code` |
| [Amazon Asin Html Live API](https://www.nexscope.ai/api-docs/seo-dfs-amazon-asin-html-live?co-from=github-marketing-api) | `asin`, `location_code`, `language_code` |
| [Amazon Asin Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-amazon-asin-standard?co-from=github-marketing-api) | `asin`, `location_code`, `language_code` |
| [Amazon Asin Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-amazon-asin-standard-html?co-from=github-marketing-api) | `asin`, `location_code`, `language_code` |
| [Amazon Product Rank Overview API](https://www.nexscope.ai/api-docs/seo-dfs-amazon-product-rank?co-from=github-marketing-api) | `asins`, `location_code`, `language_code` |
| [Amazon Product Search Advanced Live API](https://www.nexscope.ai/api-docs/seo-dfs-amazon-products-advanced-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Amazon Product Search Html Live API](https://www.nexscope.ai/api-docs/seo-dfs-amazon-products-html-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Amazon Product Search Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-amazon-products-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Amazon Product Search Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-amazon-products-standard-html?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Amazon Ranked Keywords API](https://www.nexscope.ai/api-docs/seo-dfs-amazon-ranked-keywords?co-from=github-marketing-api) | `asin`, `location_code`, `language_code` |
| [Amazon Sellers Advanced Live API](https://www.nexscope.ai/api-docs/seo-dfs-amazon-sellers-advanced-live?co-from=github-marketing-api) | `asin`, `location_code`, `language_code` |
| [Amazon Sellers Html Live API](https://www.nexscope.ai/api-docs/seo-dfs-amazon-sellers-html-live?co-from=github-marketing-api) | `asin`, `location_code`, `language_code` |
| [Amazon Sellers Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-amazon-sellers-standard?co-from=github-marketing-api) | `asin`, `location_code`, `language_code` |
| [Amazon Sellers Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-amazon-sellers-standard-html?co-from=github-marketing-api) | `asin`, `location_code`, `language_code` |
| [App Store Bulk Metrics Live API](https://www.nexscope.ai/api-docs/seo-dfs-app-store-bulk-metrics-live?co-from=github-marketing-api) | `app_ids`, `location_code`, `language_code` |
| [App Store Competitors Live API](https://www.nexscope.ai/api-docs/seo-dfs-app-store-competitors-live?co-from=github-marketing-api) | `app_id`, `location_code`, `language_code` |
| [App Store Info Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-app-store-info-standard?co-from=github-marketing-api) | `app_id`, `location_code`, `language_code` |
| [App Store Intersection Live API](https://www.nexscope.ai/api-docs/seo-dfs-app-store-intersection-live?co-from=github-marketing-api) | `app_ids`, `location_code`, `language_code` |
| [App Store Keywords Live API](https://www.nexscope.ai/api-docs/seo-dfs-app-store-keywords-live?co-from=github-marketing-api) | `app_id`, `location_code`, `language_code` |
| [App Store List Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-app-store-list-standard?co-from=github-marketing-api) | `app_collection`, `location_code`, `language_code` |
| [App Store Listing Search Live API](https://www.nexscope.ai/api-docs/seo-dfs-app-store-listing-search-live?co-from=github-marketing-api) | `title` |
| [App Store Reviews Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-app-store-reviews-standard?co-from=github-marketing-api) | `app_id`, `location_code`, `language_code` |
| [App Store Search Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-app-store-search-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Baidu Organic Search Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-baidu-organic-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Baidu Organic Search Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-baidu-organic-standard-html?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Baidu Organic Search Standard (regular) API](https://www.nexscope.ai/api-docs/seo-dfs-baidu-organic-standard-regular?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Bing Audience Standard API](https://www.nexscope.ai/api-docs/seo-dfs-bing-audience-standard?co-from=github-marketing-api) | `location_code` |
| [Bing Keyword Performance Standard API](https://www.nexscope.ai/api-docs/seo-dfs-bing-keyword-performance-standard?co-from=github-marketing-api) | `keywords`, `location_code`, `language_code` |
| [Bing Keyword Suggestions For Url Standard API](https://www.nexscope.ai/api-docs/seo-dfs-bing-keyword-suggestions-for-url-standard?co-from=github-marketing-api) | `target`, `language_code` |
| [Bing Keywords For Keywords Standard API](https://www.nexscope.ai/api-docs/seo-dfs-bing-keywords-for-keywords-standard?co-from=github-marketing-api) | `keywords`, `location_code`, `language_code` |
| [Bing Keywords For Site Standard API](https://www.nexscope.ai/api-docs/seo-dfs-bing-keywords-for-site-standard?co-from=github-marketing-api) | `target`, `location_code`, `language_code` |
| [Bing Organic Search Advanced Live API](https://www.nexscope.ai/api-docs/seo-dfs-bing-organic-advanced-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Bing Organic Search Html Live API](https://www.nexscope.ai/api-docs/seo-dfs-bing-organic-html-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Bing Organic Search Regular Live API](https://www.nexscope.ai/api-docs/seo-dfs-bing-organic-regular-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Bing Organic Search Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-bing-organic-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Bing Organic Search Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-bing-organic-standard-html?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Bing Organic Search Standard (regular) API](https://www.nexscope.ai/api-docs/seo-dfs-bing-organic-standard-regular?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Bing Search Volume Standard API](https://www.nexscope.ai/api-docs/seo-dfs-bing-search-volume-standard?co-from=github-marketing-api) | `keywords`, `location_code`, `language_code` |
| [Bing Volume History Standard API](https://www.nexscope.ai/api-docs/seo-dfs-bing-volume-history-standard?co-from=github-marketing-api) | `keywords`, `location_code`, `language_code` |
| [Chat Gpt Llm Scraper Advanced Live API](https://www.nexscope.ai/api-docs/seo-dfs-chat-gpt-llm-scraper-advanced-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Chat Gpt Llm Scraper Html Live API](https://www.nexscope.ai/api-docs/seo-dfs-chat-gpt-llm-scraper-html-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Chat Gpt Llm Scraper Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-chat-gpt-llm-scraper-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Chat Gpt Llm Scraper Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-chat-gpt-llm-scraper-standard-html?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Chat Gpt Responses Standard API](https://www.nexscope.ai/api-docs/seo-dfs-chat-gpt-responses-standard?co-from=github-marketing-api) | `user_prompt`, `model_name` |
| [Claude Llm Responses Live API](https://www.nexscope.ai/api-docs/seo-dfs-claude-llm-responses-live?co-from=github-marketing-api) | `user_prompt`, `model_name` |
| [Claude Responses Standard API](https://www.nexscope.ai/api-docs/seo-dfs-claude-responses-standard?co-from=github-marketing-api) | `user_prompt`, `model_name` |
| [Gemini Llm Responses Live API](https://www.nexscope.ai/api-docs/seo-dfs-gemini-llm-responses-live?co-from=github-marketing-api) | `user_prompt`, `model_name` |
| [Gemini Llm Scraper Advanced Live API](https://www.nexscope.ai/api-docs/seo-dfs-gemini-llm-scraper-advanced-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Gemini Llm Scraper Html Live API](https://www.nexscope.ai/api-docs/seo-dfs-gemini-llm-scraper-html-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Gemini Llm Scraper Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-gemini-llm-scraper-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Gemini Llm Scraper Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-gemini-llm-scraper-standard-html?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Gemini Responses Standard API](https://www.nexscope.ai/api-docs/seo-dfs-gemini-responses-standard?co-from=github-marketing-api) | `user_prompt`, `model_name` |
| [Google Ads Advertisers Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-google-advertisers-standard?co-from=github-marketing-api) | `keyword`, `location_code` |
| [Google Ads Forecast Standard API](https://www.nexscope.ai/api-docs/seo-dfs-google-ads-forecast-standard?co-from=github-marketing-api) | `keywords`, `bid`, `match` |
| [Google Ads Keywords For Keywords Standard API](https://www.nexscope.ai/api-docs/seo-dfs-google-ads-keywords-for-keywords-standard?co-from=github-marketing-api) | `keywords` |
| [Google Ads Keywords For Site Standard API](https://www.nexscope.ai/api-docs/seo-dfs-google-ads-keywords-for-site-standard?co-from=github-marketing-api) | `target` |
| [Google Ads Search Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-google-ads-search-standard?co-from=github-marketing-api) | `target` |
| [Google Ads Search Volume Standard API](https://www.nexscope.ai/api-docs/seo-dfs-google-ads-search-volume-standard?co-from=github-marketing-api) | `keywords` |
| [Google AI Mode Advanced Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-ai-mode-advanced-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google AI Mode Html Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-ai-mode-html-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google AI Mode Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-google-ai-mode-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google AI Mode Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-google-ai-mode-standard-html?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Autocomplete Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-google-autocomplete-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Business Extended Reviews Standard API](https://www.nexscope.ai/api-docs/seo-dfs-google-business-extended-reviews-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Business Info Standard API](https://www.nexscope.ai/api-docs/seo-dfs-google-business-info-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Business Questions Standard API](https://www.nexscope.ai/api-docs/seo-dfs-google-business-questions-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Business Reviews Standard API](https://www.nexscope.ai/api-docs/seo-dfs-google-business-reviews-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Business Updates Standard API](https://www.nexscope.ai/api-docs/seo-dfs-google-business-updates-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Dataset Info Advanced Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-dataset-info-advanced-live?co-from=github-marketing-api) | `dataset_id`, `language_code` |
| [Google Dataset Info Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-google-dataset-info-standard?co-from=github-marketing-api) | `dataset_id`, `language_code` |
| [Google Dataset Search Advanced Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-dataset-search-advanced-live?co-from=github-marketing-api) | `keyword`, `language_code` |
| [Google Dataset Search Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-google-dataset-search-standard?co-from=github-marketing-api) | `keyword`, `language_code` |
| [Google Finance Explore Advanced Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-finance-explore-advanced-live?co-from=github-marketing-api) | `location_code`, `language_code` |
| [Google Finance Explore Html Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-finance-explore-html-live?co-from=github-marketing-api) | `location_code`, `language_code` |
| [Google Finance Explore Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-google-finance-explore-standard?co-from=github-marketing-api) | `location_code`, `language_code` |
| [Google Finance Explore Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-google-finance-explore-standard-html?co-from=github-marketing-api) | `location_code`, `language_code` |
| [Google Finance Markets Advanced Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-finance-markets-advanced-live?co-from=github-marketing-api) | `location_code`, `language_code` |
| [Google Finance Markets Html Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-finance-markets-html-live?co-from=github-marketing-api) | `location_code`, `language_code` |
| [Google Finance Markets Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-google-finance-markets-standard?co-from=github-marketing-api) | `location_code`, `language_code` |
| [Google Finance Markets Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-google-finance-markets-standard-html?co-from=github-marketing-api) | `location_code`, `language_code` |
| [Google Finance Quote Advanced Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-finance-quote-advanced-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Finance Quote Html Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-finance-quote-html-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Finance Quote Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-google-finance-quote-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Finance Quote Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-google-finance-quote-standard-html?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Finance Ticker Search Advanced Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-finance-ticker-advanced-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Finance Ticker Search Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-google-finance-ticker-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Hotel Info Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-google-hotel-info-standard?co-from=github-marketing-api) | `hotel_identifier`, `location_code`, `language_code` |
| [Google Hotel Info Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-google-hotel-info-standard-html?co-from=github-marketing-api) | `hotel_identifier`, `location_code`, `language_code` |
| [Google Hotel Searches Standard API](https://www.nexscope.ai/api-docs/seo-dfs-google-hotel-searches-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Images Html Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-images-html-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Images Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-google-images-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Images Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-google-images-standard-html?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Jobs Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-google-jobs-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Jobs Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-google-jobs-standard-html?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Local Finder Html Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-local-html-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Local Finder Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-google-local-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Local Finder Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-google-local-standard-html?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Maps Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-google-maps-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google News Html Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-news-html-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google News Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-google-news-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google News Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-google-news-standard-html?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Organic Search Html Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-organic-html-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Organic Search Regular Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-organic-regular-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Organic Search Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-google-organic-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Organic Search Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-google-organic-standard-html?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Organic Search Standard (regular) API](https://www.nexscope.ai/api-docs/seo-dfs-google-organic-standard-regular?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Play Bulk Metrics Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-play-bulk-metrics-live?co-from=github-marketing-api) | `app_ids`, `location_code`, `language_code` |
| [Google Play Competitors Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-play-competitors-live?co-from=github-marketing-api) | `app_id`, `location_code`, `language_code` |
| [Google Play Info Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-google-play-info-standard?co-from=github-marketing-api) | `app_id`, `location_code`, `language_code` |
| [Google Play Info Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-google-play-info-standard-html?co-from=github-marketing-api) | `app_id`, `location_code`, `language_code` |
| [Google Play Intersection Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-play-intersection-live?co-from=github-marketing-api) | `app_ids`, `location_code`, `language_code` |
| [Google Play Keywords Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-play-keywords-live?co-from=github-marketing-api) | `app_id`, `location_code`, `language_code` |
| [Google Play List Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-google-play-list-standard?co-from=github-marketing-api) | `app_collection`, `location_code`, `language_code` |
| [Google Play List Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-google-play-list-standard-html?co-from=github-marketing-api) | `app_collection`, `location_code`, `language_code` |
| [Google Play Listing Search Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-play-listing-search-live?co-from=github-marketing-api) | `title` |
| [Google Play Reviews Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-google-play-reviews-standard?co-from=github-marketing-api) | `app_id`, `location_code`, `language_code` |
| [Google Play Reviews Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-google-play-reviews-standard-html?co-from=github-marketing-api) | `app_id`, `location_code`, `language_code` |
| [Google Play Search Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-google-play-search-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Play Search Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-google-play-search-standard-html?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Search By Image Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-google-search-by-image-standard-html?co-from=github-marketing-api) | `image_url`, `location_code`, `language_code` |
| [Google Shopping Advertisement URL API](https://www.nexscope.ai/api-docs/seo-dfs-google-shopping-ad-url?co-from=github-marketing-api) | `shop_ad_aclk` |
| [Google Shopping Products Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-google-shopping-products-standard-html?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Shopping Reviews Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-google-shopping-reviews-standard?co-from=github-marketing-api) | `gid`, `location_code`, `language_code` |
| [Google Trends Standard API](https://www.nexscope.ai/api-docs/seo-dfs-google-trends-standard?co-from=github-marketing-api) | `keywords` |
| [Llm Target Metrics Lite Live API](https://www.nexscope.ai/api-docs/seo-dfs-llm-target-metrics-lite-live?co-from=github-marketing-api) | `keyword` |
| [Llm Top Mentioned Brand Categories Lite Live API](https://www.nexscope.ai/api-docs/seo-dfs-llm-top-mentioned-brand-categories-lite-live?co-from=github-marketing-api) | `keyword` |
| [Llm Top Mentioned Brands Lite Live API](https://www.nexscope.ai/api-docs/seo-dfs-llm-top-mentioned-brands-lite-live?co-from=github-marketing-api) | `keyword` |
| [Llm Top Mentioned Domains Lite Live API](https://www.nexscope.ai/api-docs/seo-dfs-llm-top-mentioned-domains-lite-live?co-from=github-marketing-api) | `keyword` |
| [Llm Top Mentioned Pages Lite Live API](https://www.nexscope.ai/api-docs/seo-dfs-llm-top-mentioned-pages-lite-live?co-from=github-marketing-api) | `keyword` |
| [Naver Organic Search Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-naver-organic-standard?co-from=github-marketing-api) | `keyword` |
| [Naver Organic Search Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-naver-organic-standard-html?co-from=github-marketing-api) | `keyword` |
| [Naver Organic Search Standard (regular) API](https://www.nexscope.ai/api-docs/seo-dfs-naver-organic-standard-regular?co-from=github-marketing-api) | `keyword` |
| [Perplexity Llm Responses Live API](https://www.nexscope.ai/api-docs/seo-dfs-perplexity-llm-responses-live?co-from=github-marketing-api) | `user_prompt`, `model_name` |
| [Seznam Organic Search Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-seznam-organic-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Seznam Organic Search Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-seznam-organic-standard-html?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Seznam Organic Search Standard (regular) API](https://www.nexscope.ai/api-docs/seo-dfs-seznam-organic-standard-regular?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Tripadvisor Reviews Standard API](https://www.nexscope.ai/api-docs/seo-dfs-tripadvisor-reviews-standard?co-from=github-marketing-api) | `keyword`, `location_code` |
| [Tripadvisor Search Standard API](https://www.nexscope.ai/api-docs/seo-dfs-tripadvisor-search-standard?co-from=github-marketing-api) | `keyword`, `location_code` |
| [Trustpilot Reviews Standard API](https://www.nexscope.ai/api-docs/seo-dfs-trustpilot-reviews-standard?co-from=github-marketing-api) | `domain` |
| [Trustpilot Search Standard API](https://www.nexscope.ai/api-docs/seo-dfs-trustpilot-search-standard?co-from=github-marketing-api) | `keyword` |
| [Website Crawl Source Standard API](https://www.nexscope.ai/api-docs/seo-dfs-crawl-source-standard?co-from=github-marketing-api) | `target`, `enable_content_parsing` |
| [Yahoo Organic Search Advanced Live API](https://www.nexscope.ai/api-docs/seo-dfs-yahoo-organic-advanced-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Yahoo Organic Search Html Live API](https://www.nexscope.ai/api-docs/seo-dfs-yahoo-organic-html-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Yahoo Organic Search Regular Live API](https://www.nexscope.ai/api-docs/seo-dfs-yahoo-organic-regular-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Yahoo Organic Search Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-yahoo-organic-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Yahoo Organic Search Standard (html) API](https://www.nexscope.ai/api-docs/seo-dfs-yahoo-organic-standard-html?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Yahoo Organic Search Standard (regular) API](https://www.nexscope.ai/api-docs/seo-dfs-yahoo-organic-standard-regular?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [YouTube Organic Search Advanced Live API](https://www.nexscope.ai/api-docs/seo-dfs-youtube-organic-advanced-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [YouTube Organic Search Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-youtube-organic-standard?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [YouTube Video Comments Advanced Live API](https://www.nexscope.ai/api-docs/seo-dfs-youtube-video-comments-advanced-live?co-from=github-marketing-api) | `video_id`, `location_code`, `language_code` |
| [YouTube Video Comments Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-youtube-video-comments-standard?co-from=github-marketing-api) | `video_id`, `location_code`, `language_code` |
| [YouTube Video Info Advanced Live API](https://www.nexscope.ai/api-docs/seo-dfs-youtube-video-info-advanced-live?co-from=github-marketing-api) | `video_id`, `location_code`, `language_code` |
| [YouTube Video Info Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-youtube-video-info-standard?co-from=github-marketing-api) | `video_id`, `location_code`, `language_code` |
| [YouTube Video Subtitles Advanced Live API](https://www.nexscope.ai/api-docs/seo-dfs-youtube-video-subtitles-advanced-live?co-from=github-marketing-api) | `video_id`, `location_code`, `language_code` |
| [YouTube Video Subtitles Standard (advanced) API](https://www.nexscope.ai/api-docs/seo-dfs-youtube-video-subtitles-standard?co-from=github-marketing-api) | `video_id`, `location_code`, `language_code` |

[Back To Catalog](#nexscope-marketing-api-catalog)

<a id="marketing-competitors"></a>

## Competitors & Traffic

This section lists 13 operations. See [Competitors Traffic](#competitors-traffic) for 1 related operations.

| Operation | Required Fields |
| --- | --- |
| [Category Related Domain Monthly Comparison](https://www.nexscope.ai/api-docs/seo-category-domain-comparison?co-from=github-marketing-api) | `categoryIds`, `firstMonth`, `secondMonth` |
| [Domain Historical Ranking Distribution](https://www.nexscope.ai/api-docs/seo-domain-rank-history?co-from=github-marketing-api) | `target`, `fromMonth`, `toMonth` |
| [Domain Organic and Paid Rank Overview](https://www.nexscope.ai/api-docs/seo-domain-rank-overview?co-from=github-marketing-api) | `target` |
| [Domain Organic Keyword Intersection](https://www.nexscope.ai/api-docs/seo-domain-keyword-intersection?co-from=github-marketing-api) | `target1`, `target2` |
| [Domain Organic Ranked Keywords](https://www.nexscope.ai/api-docs/seo-domain-ranked-keywords?co-from=github-marketing-api) | `target` |
| [Historical Multi-Domain Traffic Comparison](https://www.nexscope.ai/api-docs/seo-domain-traffic-history?co-from=github-marketing-api) | `targets`, `fromMonth`, `toMonth` |
| [Multiple Target Organic and Paid Traffic Estimates](https://www.nexscope.ai/api-docs/seo-target-traffic-estimates?co-from=github-marketing-api) | `targets` |
| [Organic Keyword Set Competitors](https://www.nexscope.ai/api-docs/seo-serp-competitors?co-from=github-marketing-api) | `keywords` |
| [Page Organic Keyword Intersection](https://www.nexscope.ai/api-docs/seo-page-keyword-intersection?co-from=github-marketing-api) | `page1`, `page2` |
| [Ranked Keyword Domain Categories](https://www.nexscope.ai/api-docs/seo-domain-categories?co-from=github-marketing-api) | `target` |
| [Shared Organic Keyword Competitors](https://www.nexscope.ai/api-docs/seo-domain-competitors?co-from=github-marketing-api) | `target` |
| [Subdomain Organic Performance](https://www.nexscope.ai/api-docs/seo-subdomain-performance?co-from=github-marketing-api) | `target` |
| [Top Organic Ranking Pages](https://www.nexscope.ai/api-docs/seo-top-pages?co-from=github-marketing-api) | `target` |

[Back To Catalog](#nexscope-marketing-api-catalog)

<a id="competitors-traffic"></a>

## Competitors Traffic

| Operation | Required Fields |
| --- | --- |
| [Amazon Product Competitors API](https://www.nexscope.ai/api-docs/seo-dfs-amazon-product-competitors?co-from=github-marketing-api) | `asin`, `location_code`, `language_code` |

[Back To Catalog](#nexscope-marketing-api-catalog)

<a id="marketing-pages"></a>

## Website & On-Page SEO

This section lists 20 operations. See [Pages Websites](#pages-websites) for 232 related operations.

| Operation | Required Fields |
| --- | --- |
| [Chrome UX Report API](https://www.nexscope.ai/api-docs/chrome-ux-report?co-from=github-marketing-api) | `url` |
| [Domain Technologies](https://www.nexscope.ai/api-docs/seo-domain-technologies?co-from=github-marketing-api) | `domain` |
| [Domain Whois Overview](https://www.nexscope.ai/api-docs/seo-domain-whois?co-from=github-marketing-api) | `domain` |
| [Domains by Technology](https://www.nexscope.ai/api-docs/seo-domains-by-technology?co-from=github-marketing-api) | `technology` |
| [Duplicate Page Content](https://www.nexscope.ai/api-docs/duplicate-page-content?co-from=github-marketing-api) | `task_id`, `pageUrl` |
| [Duplicate Page Tags](https://www.nexscope.ai/api-docs/duplicate-page-tags?co-from=github-marketing-api) | `task_id`, `tagType` |
| [Non Indexable Pages](https://www.nexscope.ai/api-docs/non-indexable-pages?co-from=github-marketing-api) | `task_id` |
| [Page Keyword Density](https://www.nexscope.ai/api-docs/page-keyword-density?co-from=github-marketing-api) | `task_id` |
| [Page Lighthouse Laboratory Evidence](https://www.nexscope.ai/api-docs/page-lighthouse?co-from=github-marketing-api) | `url` |
| [Page Loading Waterfall](https://www.nexscope.ai/api-docs/page-loading-waterfall?co-from=github-marketing-api) | `task_id`, `pageUrl` |
| [Page Screenshot](https://www.nexscope.ai/api-docs/page-screenshot?co-from=github-marketing-api) | `url` |
| [Page Structured Data](https://www.nexscope.ai/api-docs/page-structured-data?co-from=github-marketing-api) | `task_id`, `pageUrl` |
| [Resource Affected Pages](https://www.nexscope.ai/api-docs/resource-affected-pages?co-from=github-marketing-api) | `task_id`, `resourceUrl` |
| [SEO Page Evidence](https://www.nexscope.ai/api-docs/seo-page-evidence?co-from=github-marketing-api) | `url` |
| [Web Brand Mentions](https://www.nexscope.ai/api-docs/seo-web-brand-mentions?co-from=github-marketing-api) | `keyword` |
| [Website Audit Summary](https://www.nexscope.ai/api-docs/website-audit-summary?co-from=github-marketing-api) | `target` |
| [Website Links](https://www.nexscope.ai/api-docs/website-links?co-from=github-marketing-api) | `task_id` |
| [Website Page Checks](https://www.nexscope.ai/api-docs/website-page-checks?co-from=github-marketing-api) | `task_id` |
| [Website Redirect Chains](https://www.nexscope.ai/api-docs/website-redirect-chains?co-from=github-marketing-api) | `task_id` |
| [Website Resource Status](https://www.nexscope.ai/api-docs/website-resource-status?co-from=github-marketing-api) | `task_id` |

[Back To Catalog](#nexscope-marketing-api-catalog)

<a id="pages-websites"></a>

## Pages Websites

| Operation | Required Fields |
| --- | --- |
| [Ai Optimization Ai Keyword Data Available Filters API](https://www.nexscope.ai/api-docs/seo-dfs-ref-ai-ai-keyword-data-available-filters?co-from=github-marketing-api) | — |
| [Ai Optimization Ai Keyword Data Locations And Languages API](https://www.nexscope.ai/api-docs/seo-dfs-ref-ai-ai-keyword-data-locales?co-from=github-marketing-api) | — |
| [Ai Optimization Chat Gpt Llm Responses Models API](https://www.nexscope.ai/api-docs/seo-dfs-reference-ai-optimization-chat-gpt-llm-responses-models?co-from=github-marketing-api) | — |
| [Ai Optimization Chat Gpt Llm Scraper Languages API](https://www.nexscope.ai/api-docs/seo-dfs-reference-ai-optimization-chat-gpt-llm-scraper-languages?co-from=github-marketing-api) | — |
| [Ai Optimization Chat Gpt Llm Scraper Locations API](https://www.nexscope.ai/api-docs/seo-dfs-reference-ai-optimization-chat-gpt-llm-scraper-locations?co-from=github-marketing-api) | — |
| [Ai Optimization Chat Gpt Llm Scraper Locations By Country API](https://www.nexscope.ai/api-docs/seo-dfs-ref-ai-chat-gpt-llm-scraper-locations-country?co-from=github-marketing-api) | `country` |
| [Ai Optimization Claude Llm Responses Models API](https://www.nexscope.ai/api-docs/seo-dfs-reference-ai-optimization-claude-llm-responses-models?co-from=github-marketing-api) | — |
| [Ai Optimization Gemini Llm Responses Models API](https://www.nexscope.ai/api-docs/seo-dfs-reference-ai-optimization-gemini-llm-responses-models?co-from=github-marketing-api) | — |
| [Ai Optimization Gemini Llm Scraper Languages API](https://www.nexscope.ai/api-docs/seo-dfs-reference-ai-optimization-gemini-llm-scraper-languages?co-from=github-marketing-api) | — |
| [Ai Optimization Gemini Llm Scraper Locations API](https://www.nexscope.ai/api-docs/seo-dfs-reference-ai-optimization-gemini-llm-scraper-locations?co-from=github-marketing-api) | — |
| [Ai Optimization Llm Mentions Available Filters API](https://www.nexscope.ai/api-docs/seo-dfs-reference-ai-optimization-llm-mentions-available-filters?co-from=github-marketing-api) | — |
| [Ai Optimization Llm Mentions Locations And Languages API](https://www.nexscope.ai/api-docs/seo-dfs-ref-ai-llm-mentions-locales?co-from=github-marketing-api) | — |
| [Ai Optimization Perplexity Llm Responses Models API](https://www.nexscope.ai/api-docs/seo-dfs-ref-ai-perplexity-llm-responses-models?co-from=github-marketing-api) | — |
| [App Data Apple App Listings Categories API](https://www.nexscope.ai/api-docs/seo-dfs-reference-app-data-apple-app-listings-categories?co-from=github-marketing-api) | — |
| [App Data Apple Categories API](https://www.nexscope.ai/api-docs/seo-dfs-reference-app-data-apple-categories?co-from=github-marketing-api) | — |
| [App Data Apple Languages API](https://www.nexscope.ai/api-docs/seo-dfs-reference-app-data-apple-languages?co-from=github-marketing-api) | — |
| [App Data Apple Locations API](https://www.nexscope.ai/api-docs/seo-dfs-reference-app-data-apple-locations?co-from=github-marketing-api) | — |
| [App Data Google App Listings Categories API](https://www.nexscope.ai/api-docs/seo-dfs-reference-app-data-google-app-listings-categories?co-from=github-marketing-api) | — |
| [App Data Google Categories API](https://www.nexscope.ai/api-docs/seo-dfs-reference-app-data-google-categories?co-from=github-marketing-api) | — |
| [App Data Google Languages API](https://www.nexscope.ai/api-docs/seo-dfs-reference-app-data-google-languages?co-from=github-marketing-api) | — |
| [App Data Google Locations API](https://www.nexscope.ai/api-docs/seo-dfs-reference-app-data-google-locations?co-from=github-marketing-api) | — |
| [App Data Google Locations By Country API](https://www.nexscope.ai/api-docs/seo-dfs-reference-app-data-google-locations-by-country?co-from=github-marketing-api) | `country` |
| [Appendix Errors API](https://www.nexscope.ai/api-docs/seo-dfs-reference-appendix-errors?co-from=github-marketing-api) | — |
| [Appendix Status API](https://www.nexscope.ai/api-docs/seo-dfs-reference-appendix-status?co-from=github-marketing-api) | — |
| [Backlinks Available Filters API](https://www.nexscope.ai/api-docs/seo-dfs-reference-backlinks-available-filters?co-from=github-marketing-api) | — |
| [Backlinks Index API](https://www.nexscope.ai/api-docs/seo-dfs-reference-backlinks-index?co-from=github-marketing-api) | — |
| [Business Category Aggregation Live API](https://www.nexscope.ai/api-docs/seo-dfs-business-category-aggregation-live?co-from=github-marketing-api) | `categories` |
| [Business Data Business Listings Available Filters API](https://www.nexscope.ai/api-docs/seo-dfs-ref-business-business-listings-available-filters?co-from=github-marketing-api) | — |
| [Business Data Business Listings Categories API](https://www.nexscope.ai/api-docs/seo-dfs-reference-business-data-business-listings-categories?co-from=github-marketing-api) | — |
| [Business Data Business Listings Locations API](https://www.nexscope.ai/api-docs/seo-dfs-reference-business-data-business-listings-locations?co-from=github-marketing-api) | — |
| [Business Data Google Languages API](https://www.nexscope.ai/api-docs/seo-dfs-reference-business-data-google-languages?co-from=github-marketing-api) | — |
| [Business Data Google Locations API](https://www.nexscope.ai/api-docs/seo-dfs-reference-business-data-google-locations?co-from=github-marketing-api) | — |
| [Business Data Google Locations By Country API](https://www.nexscope.ai/api-docs/seo-dfs-reference-business-data-google-locations-by-country?co-from=github-marketing-api) | `country` |
| [Business Data Tripadvisor Languages API](https://www.nexscope.ai/api-docs/seo-dfs-reference-business-data-tripadvisor-languages?co-from=github-marketing-api) | — |
| [Business Data Tripadvisor Locations API](https://www.nexscope.ai/api-docs/seo-dfs-reference-business-data-tripadvisor-locations?co-from=github-marketing-api) | — |
| [Business Data Tripadvisor Locations By Country API](https://www.nexscope.ai/api-docs/seo-dfs-reference-business-data-tripadvisor-locations-by-country?co-from=github-marketing-api) | `country` |
| [Business Listing Search Live API](https://www.nexscope.ai/api-docs/seo-dfs-business-listing-search-live?co-from=github-marketing-api) | `title` |
| [Content Analysis Available Filters API](https://www.nexscope.ai/api-docs/seo-dfs-reference-content-analysis-available-filters?co-from=github-marketing-api) | — |
| [Content Analysis Categories API](https://www.nexscope.ai/api-docs/seo-dfs-reference-content-analysis-categories?co-from=github-marketing-api) | — |
| [Content Analysis Languages API](https://www.nexscope.ai/api-docs/seo-dfs-reference-content-analysis-languages?co-from=github-marketing-api) | — |
| [Content Analysis Locations API](https://www.nexscope.ai/api-docs/seo-dfs-reference-content-analysis-locations?co-from=github-marketing-api) | — |
| [Content Category Trends API](https://www.nexscope.ai/api-docs/seo-dfs-content-category-trends?co-from=github-marketing-api) | `category_code`, `date_from` |
| [Content Phrase Trends API](https://www.nexscope.ai/api-docs/seo-dfs-content-phrase-trends?co-from=github-marketing-api) | `keyword`, `date_from` |
| [Content Rating Distribution API](https://www.nexscope.ai/api-docs/seo-dfs-content-ratings?co-from=github-marketing-api) | `keyword` |
| [Content Sentiment API](https://www.nexscope.ai/api-docs/seo-dfs-content-sentiment?co-from=github-marketing-api) | `keyword` |
| [Content Summary API](https://www.nexscope.ai/api-docs/seo-dfs-content-summary?co-from=github-marketing-api) | `keyword` |
| [Crawl Content Parsing API](https://www.nexscope.ai/api-docs/seo-dfs-crawl-content-parsing?co-from=github-marketing-api) | `sourceCallId`, `url` |
| [Crawl Force Stop API](https://www.nexscope.ai/api-docs/seo-dfs-crawl-force-stop?co-from=github-marketing-api) | `sourceCallId` |
| [Crawl Uncrawlable Resources API](https://www.nexscope.ai/api-docs/seo-dfs-crawl-uncrawlable-resources?co-from=github-marketing-api) | `sourceCallId` |
| [Domain Analytics Technologies Available Filters API](https://www.nexscope.ai/api-docs/seo-dfs-ref-domain-analytics-technologies-available-filters?co-from=github-marketing-api) | — |
| [Domain Analytics Technologies Languages API](https://www.nexscope.ai/api-docs/seo-dfs-reference-domain-analytics-technologies-languages?co-from=github-marketing-api) | — |
| [Domain Analytics Technologies Locations API](https://www.nexscope.ai/api-docs/seo-dfs-reference-domain-analytics-technologies-locations?co-from=github-marketing-api) | — |
| [Domain Analytics Technologies Technologies API](https://www.nexscope.ai/api-docs/seo-dfs-reference-domain-analytics-technologies-technologies?co-from=github-marketing-api) | — |
| [Domain Analytics Whois Available Filters API](https://www.nexscope.ai/api-docs/seo-dfs-reference-domain-analytics-whois-available-filters?co-from=github-marketing-api) | — |
| [Domains By Html Terms Live API](https://www.nexscope.ai/api-docs/seo-dfs-domains-by-html-terms-live?co-from=github-marketing-api) | `search_terms` |
| [Google Business Info Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-business-info-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Google Business Questions Live API](https://www.nexscope.ai/api-docs/seo-dfs-google-business-questions-live?co-from=github-marketing-api) | `keyword`, `location_code`, `language_code` |
| [Historical Search Volume Live API](https://www.nexscope.ai/api-docs/seo-dfs-historical-search-volume-live?co-from=github-marketing-api) | `keywords`, `location_code`, `language_code` |
| [Hotel Info Live API](https://www.nexscope.ai/api-docs/seo-dfs-hotel-info-html-live?co-from=github-marketing-api) | `hotel_identifier`, `location_code`, `language_code` |
| [Keywords Data Bing Audience Estimation Industries API](https://www.nexscope.ai/api-docs/seo-dfs-ref-keywords-bing-audience-estimation-industries?co-from=github-marketing-api) | — |
| [Keywords Data Bing Audience Estimation Job Functions API](https://www.nexscope.ai/api-docs/seo-dfs-ref-keywords-bing-audience-estimation-job-functions?co-from=github-marketing-api) | — |
| [Keywords Data Bing Keyword Performance Locations And Languages API](https://www.nexscope.ai/api-docs/seo-dfs-ref-keywords-bing-keyword-performance-locales?co-from=github-marketing-api) | — |
| [Keywords Data Bing Keyword Suggestions For Url Languages API](https://www.nexscope.ai/api-docs/seo-dfs-ref-keywords-bing-url-keyword-suggestions-languages?co-from=github-marketing-api) | — |
| [Keywords Data Bing Languages API](https://www.nexscope.ai/api-docs/seo-dfs-reference-keywords-data-bing-languages?co-from=github-marketing-api) | — |
| [Keywords Data Bing Locations API](https://www.nexscope.ai/api-docs/seo-dfs-reference-keywords-data-bing-locations?co-from=github-marketing-api) | — |
| [Keywords Data Bing Search Volume History Locations And Languages API](https://www.nexscope.ai/api-docs/seo-dfs-ref-keywords-bing-search-volume-history-locales?co-from=github-marketing-api) | — |
| [Keywords Data Clickstream Data Locations And Languages API](https://www.nexscope.ai/api-docs/seo-dfs-ref-keywords-clickstream-data-locales?co-from=github-marketing-api) | — |
| [Keywords Data Google Ads Languages API](https://www.nexscope.ai/api-docs/seo-dfs-reference-keywords-data-google-ads-languages?co-from=github-marketing-api) | — |
| [Keywords Data Google Ads Locations API](https://www.nexscope.ai/api-docs/seo-dfs-reference-keywords-data-google-ads-locations?co-from=github-marketing-api) | — |
| [Keywords Data Google Ads Locations By Country API](https://www.nexscope.ai/api-docs/seo-dfs-reference-keywords-data-google-ads-locations-by-country?co-from=github-marketing-api) | `country` |
| [Keywords Data Google Ads Status API](https://www.nexscope.ai/api-docs/seo-dfs-reference-keywords-data-google-ads-status?co-from=github-marketing-api) | — |
| [Keywords Data Google Trends Categories API](https://www.nexscope.ai/api-docs/seo-dfs-reference-keywords-data-google-trends-categories?co-from=github-marketing-api) | — |
| [Keywords Data Google Trends Languages API](https://www.nexscope.ai/api-docs/seo-dfs-reference-keywords-data-google-trends-languages?co-from=github-marketing-api) | — |
| [Keywords Data Google Trends Locations API](https://www.nexscope.ai/api-docs/seo-dfs-reference-keywords-data-google-trends-locations?co-from=github-marketing-api) | — |
| [Keywords Data Google Trends Locations By Country API](https://www.nexscope.ai/api-docs/seo-dfs-ref-keywords-google-trends-locations-country?co-from=github-marketing-api) | `country` |
| [Keywords Data Nexscope Trends Locations API](https://www.nexscope.ai/api-docs/seo-dfs-reference-keywords-data-dataforseo-trends-locations?co-from=github-marketing-api) | — |
| [Keywords Data Nexscope Trends Locations By Country API](https://www.nexscope.ai/api-docs/seo-dfs-ref-keywords-dataforseo-trends-locations-country?co-from=github-marketing-api) | `country` |
| [Lighthouse Live Live API](https://www.nexscope.ai/api-docs/seo-dfs-lighthouse-live-live?co-from=github-marketing-api) | `url` |
| [Merchant Amazon Languages API](https://www.nexscope.ai/api-docs/seo-dfs-reference-merchant-amazon-languages?co-from=github-marketing-api) | — |
| [Merchant Amazon Locations API](https://www.nexscope.ai/api-docs/seo-dfs-reference-merchant-amazon-locations?co-from=github-marketing-api) | — |
| [Merchant Amazon Locations By Country API](https://www.nexscope.ai/api-docs/seo-dfs-reference-merchant-amazon-locations-by-country?co-from=github-marketing-api) | `country` |
| [Merchant Google Languages API](https://www.nexscope.ai/api-docs/seo-dfs-reference-merchant-google-languages?co-from=github-marketing-api) | — |
| [Merchant Google Locations API](https://www.nexscope.ai/api-docs/seo-dfs-reference-merchant-google-locations?co-from=github-marketing-api) | — |
| [Merchant Google Locations By Country API](https://www.nexscope.ai/api-docs/seo-dfs-reference-merchant-google-locations-by-country?co-from=github-marketing-api) | `country` |
| [Nexscope Labs Available Filters API](https://www.nexscope.ai/api-docs/seo-dfs-reference-dataforseo-labs-available-filters?co-from=github-marketing-api) | — |
| [Nexscope Labs Categories API](https://www.nexscope.ai/api-docs/seo-dfs-reference-dataforseo-labs-categories?co-from=github-marketing-api) | — |
| [Nexscope Labs Google Available History API](https://www.nexscope.ai/api-docs/seo-dfs-reference-dataforseo-labs-google-available-history?co-from=github-marketing-api) | — |
| [Nexscope Labs Google Categories For Keywords Languages API](https://www.nexscope.ai/api-docs/seo-dfs-ref-labs-google-keyword-categories-languages?co-from=github-marketing-api) | — |
| [Nexscope Labs Locations And Languages API](https://www.nexscope.ai/api-docs/seo-dfs-reference-dataforseo-labs-locations-and-languages?co-from=github-marketing-api) | — |
| [Nexscope Labs Status API](https://www.nexscope.ai/api-docs/seo-dfs-reference-dataforseo-labs-status?co-from=github-marketing-api) | — |
| [On Page Available Filters API](https://www.nexscope.ai/api-docs/seo-dfs-reference-on-page-available-filters?co-from=github-marketing-api) | — |
| [On Page Lighthouse Audits API](https://www.nexscope.ai/api-docs/seo-dfs-reference-on-page-lighthouse-audits?co-from=github-marketing-api) | — |
| [On Page Lighthouse Languages API](https://www.nexscope.ai/api-docs/seo-dfs-reference-on-page-lighthouse-languages?co-from=github-marketing-api) | — |
| [On Page Lighthouse Versions API](https://www.nexscope.ai/api-docs/seo-dfs-reference-on-page-lighthouse-versions?co-from=github-marketing-api) | — |
| [Owned Ai Optimization Chat Gpt Llm Responses Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-ai-optimization-chat-gpt-llm-responses-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Ai Optimization Chat Gpt Llm Scraper Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-ai-optimization-chat-gpt-llm-scraper-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Ai Optimization Claude Llm Responses Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-ai-optimization-claude-llm-responses-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Ai Optimization Gemini Llm Responses Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-ai-optimization-gemini-llm-responses-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Ai Optimization Gemini Llm Scraper Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-ai-optimization-gemini-llm-scraper-tasks-ready?co-from=github-marketing-api) | — |
| [Owned App Data Apple App Info Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-app-data-apple-app-info-tasks-ready?co-from=github-marketing-api) | — |
| [Owned App Data Apple App List Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-app-data-apple-app-list-tasks-ready?co-from=github-marketing-api) | — |
| [Owned App Data Apple App Reviews Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-app-data-apple-app-reviews-tasks-ready?co-from=github-marketing-api) | — |
| [Owned App Data Apple App Searches Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-app-data-apple-app-searches-tasks-ready?co-from=github-marketing-api) | — |
| [Owned App Data Errors API](https://www.nexscope.ai/api-docs/seo-dfs-owned-app-data-errors?co-from=github-marketing-api) | — |
| [Owned App Data Google App Info Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-app-data-google-app-info-tasks-ready?co-from=github-marketing-api) | — |
| [Owned App Data Google App List Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-app-data-google-app-list-tasks-ready?co-from=github-marketing-api) | — |
| [Owned App Data Google App Reviews Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-app-data-google-app-reviews-tasks-ready?co-from=github-marketing-api) | — |
| [Owned App Data Google App Searches Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-app-data-google-app-searches-tasks-ready?co-from=github-marketing-api) | — |
| [Owned App Data Id List API](https://www.nexscope.ai/api-docs/seo-dfs-owned-app-data-id-list?co-from=github-marketing-api) | `datetime_from`, `datetime_to` |
| [Owned App Data Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-app-data-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Backlinks Errors API](https://www.nexscope.ai/api-docs/seo-dfs-owned-backlinks-errors?co-from=github-marketing-api) | — |
| [Owned Backlinks Id List API](https://www.nexscope.ai/api-docs/seo-dfs-owned-backlinks-id-list?co-from=github-marketing-api) | `datetime_from`, `datetime_to` |
| [Owned Business Data Errors API](https://www.nexscope.ai/api-docs/seo-dfs-owned-business-data-errors?co-from=github-marketing-api) | — |
| [Owned Business Data Google Extended Reviews Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-business-data-google-extended-reviews-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Business Data Google Hotel Info Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-business-data-google-hotel-info-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Business Data Google Hotel Searches Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-business-data-google-hotel-searches-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Business Data Google My Business Info Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-business-data-google-my-business-info-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Business Data Google My Business Updates Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-business-google-my-business-updates-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Business Data Google Questions And Answers Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-business-google-questions-and-answers-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Business Data Google Reviews Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-business-data-google-reviews-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Business Data Id List API](https://www.nexscope.ai/api-docs/seo-dfs-owned-business-data-id-list?co-from=github-marketing-api) | `datetime_from`, `datetime_to` |
| [Owned Business Data Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-business-data-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Business Data Tripadvisor Reviews Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-business-data-tripadvisor-reviews-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Business Data Tripadvisor Search Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-business-data-tripadvisor-search-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Business Data Trustpilot Reviews Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-business-data-trustpilot-reviews-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Business Data Trustpilot Search Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-business-data-trustpilot-search-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Content Analysis Id List API](https://www.nexscope.ai/api-docs/seo-dfs-owned-content-analysis-id-list?co-from=github-marketing-api) | `datetime_from`, `datetime_to` |
| [Owned Domain Analytics Errors API](https://www.nexscope.ai/api-docs/seo-dfs-owned-domain-analytics-errors?co-from=github-marketing-api) | — |
| [Owned Domain Analytics Id List API](https://www.nexscope.ai/api-docs/seo-dfs-owned-domain-analytics-id-list?co-from=github-marketing-api) | `datetime_from`, `datetime_to` |
| [Owned Keywords Data Bing Audience Estimation Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-keywords-data-bing-audience-estimation-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Keywords Data Bing Keyword Performance Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-keywords-data-bing-keyword-performance-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Keywords Data Bing Keyword Suggestions For Url Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-keywords-bing-url-keyword-suggestions-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Keywords Data Bing Keywords For Keywords Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-keywords-bing-keyword-ideas-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Keywords Data Bing Keywords For Site Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-keywords-data-bing-keywords-for-site-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Keywords Data Bing Search Volume History Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-keywords-bing-search-volume-history-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Keywords Data Bing Search Volume Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-keywords-data-bing-search-volume-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Keywords Data Errors API](https://www.nexscope.ai/api-docs/seo-dfs-owned-keywords-data-errors?co-from=github-marketing-api) | — |
| [Owned Keywords Data Google Ads Ad Traffic By Keywords Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-keywords-ads-ad-traffic-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Keywords Data Google Ads Keywords For Keywords Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-keywords-ads-keyword-ideas-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Keywords Data Google Ads Keywords For Site Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-keywords-ads-keywords-for-site-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Keywords Data Google Ads Search Volume Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-keywords-data-google-ads-search-volume-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Keywords Data Google Trends Explore Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-keywords-data-google-trends-explore-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Keywords Data Id List API](https://www.nexscope.ai/api-docs/seo-dfs-owned-keywords-data-id-list?co-from=github-marketing-api) | `datetime_from`, `datetime_to` |
| [Owned Merchant Amazon Asin Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-merchant-amazon-asin-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Merchant Amazon Products Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-merchant-amazon-products-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Merchant Amazon Sellers Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-merchant-amazon-sellers-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Merchant Errors API](https://www.nexscope.ai/api-docs/seo-dfs-owned-merchant-errors?co-from=github-marketing-api) | — |
| [Owned Merchant Google Product Info Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-merchant-google-product-info-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Merchant Google Products Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-merchant-google-products-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Merchant Google Reviews Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-merchant-google-reviews-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Merchant Google Sellers Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-merchant-google-sellers-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Merchant Id List API](https://www.nexscope.ai/api-docs/seo-dfs-owned-merchant-id-list?co-from=github-marketing-api) | `datetime_from`, `datetime_to` |
| [Owned Merchant Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-merchant-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Nexscope Labs Errors API](https://www.nexscope.ai/api-docs/seo-dfs-owned-dataforseo-labs-errors?co-from=github-marketing-api) | — |
| [Owned Nexscope Labs Id List API](https://www.nexscope.ai/api-docs/seo-dfs-owned-dataforseo-labs-id-list?co-from=github-marketing-api) | `datetime_from`, `datetime_to` |
| [Owned On Page Errors API](https://www.nexscope.ai/api-docs/seo-dfs-owned-on-page-errors?co-from=github-marketing-api) | — |
| [Owned On Page Id List API](https://www.nexscope.ai/api-docs/seo-dfs-owned-on-page-id-list?co-from=github-marketing-api) | `datetime_from`, `datetime_to` |
| [Owned On Page Lighthouse Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-on-page-lighthouse-tasks-ready?co-from=github-marketing-api) | — |
| [Owned On Page Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-on-page-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Baidu Organic Tasks Fixed API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-baidu-organic-tasks-fixed?co-from=github-marketing-api) | — |
| [Owned Serp Baidu Organic Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-baidu-organic-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Bing Organic Tasks Fixed API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-bing-organic-tasks-fixed?co-from=github-marketing-api) | — |
| [Owned Serp Bing Organic Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-bing-organic-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Errors API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-errors?co-from=github-marketing-api) | — |
| [Owned Serp Google Ads Advertisers Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-ads-advertisers-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Google Ads Search Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-ads-search-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Google Ai Mode Tasks Fixed API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-ai-mode-tasks-fixed?co-from=github-marketing-api) | — |
| [Owned Serp Google Ai Mode Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-ai-mode-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Google Autocomplete Tasks Fixed API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-autocomplete-tasks-fixed?co-from=github-marketing-api) | — |
| [Owned Serp Google Autocomplete Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-autocomplete-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Google Dataset Info Tasks Fixed API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-dataset-info-tasks-fixed?co-from=github-marketing-api) | — |
| [Owned Serp Google Dataset Info Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-dataset-info-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Google Dataset Search Tasks Fixed API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-dataset-search-tasks-fixed?co-from=github-marketing-api) | — |
| [Owned Serp Google Dataset Search Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-dataset-search-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Google Finance Explore Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-finance-explore-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Google Finance Markets Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-finance-markets-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Google Finance Quote Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-finance-quote-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Google Finance Ticker Search Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-finance-ticker-search-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Google Images Tasks Fixed API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-images-tasks-fixed?co-from=github-marketing-api) | — |
| [Owned Serp Google Images Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-images-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Google Jobs Tasks Fixed API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-jobs-tasks-fixed?co-from=github-marketing-api) | — |
| [Owned Serp Google Jobs Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-jobs-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Google Local Finder Tasks Fixed API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-local-finder-tasks-fixed?co-from=github-marketing-api) | — |
| [Owned Serp Google Local Finder Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-local-finder-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Google Maps Tasks Fixed API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-maps-tasks-fixed?co-from=github-marketing-api) | — |
| [Owned Serp Google Maps Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-maps-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Google News Tasks Fixed API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-news-tasks-fixed?co-from=github-marketing-api) | — |
| [Owned Serp Google News Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-news-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Google Organic Tasks Fixed API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-organic-tasks-fixed?co-from=github-marketing-api) | — |
| [Owned Serp Google Organic Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-organic-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Google Search By Image Tasks Fixed API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-search-by-image-tasks-fixed?co-from=github-marketing-api) | — |
| [Owned Serp Google Search By Image Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-google-search-by-image-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Id List API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-id-list?co-from=github-marketing-api) | `datetime_from`, `datetime_to` |
| [Owned Serp Naver Organic Tasks Fixed API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-naver-organic-tasks-fixed?co-from=github-marketing-api) | — |
| [Owned Serp Naver Organic Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-naver-organic-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Seznam Organic Tasks Fixed API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-seznam-organic-tasks-fixed?co-from=github-marketing-api) | — |
| [Owned Serp Seznam Organic Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-seznam-organic-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Yahoo Organic Tasks Fixed API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-yahoo-organic-tasks-fixed?co-from=github-marketing-api) | — |
| [Owned Serp Yahoo Organic Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-yahoo-organic-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Youtube Organic Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-youtube-organic-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Youtube Video Comments Tasks Fixed API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-youtube-video-comments-tasks-fixed?co-from=github-marketing-api) | — |
| [Owned Serp Youtube Video Comments Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-youtube-video-comments-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Youtube Video Info Tasks Fixed API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-youtube-video-info-tasks-fixed?co-from=github-marketing-api) | — |
| [Owned Serp Youtube Video Info Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-youtube-video-info-tasks-ready?co-from=github-marketing-api) | — |
| [Owned Serp Youtube Video Subtitles Tasks Fixed API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-youtube-video-subtitles-tasks-fixed?co-from=github-marketing-api) | — |
| [Owned Serp Youtube Video Subtitles Tasks Ready API](https://www.nexscope.ai/api-docs/seo-dfs-owned-serp-youtube-video-subtitles-tasks-ready?co-from=github-marketing-api) | — |
| [Serp Baidu Languages API](https://www.nexscope.ai/api-docs/seo-dfs-reference-serp-baidu-languages?co-from=github-marketing-api) | — |
| [Serp Baidu Locations API](https://www.nexscope.ai/api-docs/seo-dfs-reference-serp-baidu-locations?co-from=github-marketing-api) | — |
| [Serp Baidu Locations By Country API](https://www.nexscope.ai/api-docs/seo-dfs-reference-serp-baidu-locations-by-country?co-from=github-marketing-api) | `country` |
| [Serp Bing Languages API](https://www.nexscope.ai/api-docs/seo-dfs-reference-serp-bing-languages?co-from=github-marketing-api) | — |
| [Serp Bing Locations API](https://www.nexscope.ai/api-docs/seo-dfs-reference-serp-bing-locations?co-from=github-marketing-api) | — |
| [Serp Bing Locations By Country API](https://www.nexscope.ai/api-docs/seo-dfs-reference-serp-bing-locations-by-country?co-from=github-marketing-api) | `country` |
| [Serp Google Ads Advertisers Locations API](https://www.nexscope.ai/api-docs/seo-dfs-reference-serp-google-ads-advertisers-locations?co-from=github-marketing-api) | — |
| [Serp Google Ads Search Locations API](https://www.nexscope.ai/api-docs/seo-dfs-reference-serp-google-ads-search-locations?co-from=github-marketing-api) | — |
| [Serp Google Ai Mode Languages API](https://www.nexscope.ai/api-docs/seo-dfs-reference-serp-google-ai-mode-languages?co-from=github-marketing-api) | — |
| [Serp Google Jobs Locations API](https://www.nexscope.ai/api-docs/seo-dfs-reference-serp-google-jobs-locations?co-from=github-marketing-api) | — |
| [Serp Google Languages API](https://www.nexscope.ai/api-docs/seo-dfs-reference-serp-google-languages?co-from=github-marketing-api) | — |
| [Serp Google Locations API](https://www.nexscope.ai/api-docs/seo-dfs-reference-serp-google-locations?co-from=github-marketing-api) | — |
| [Serp Google Locations By Country API](https://www.nexscope.ai/api-docs/seo-dfs-reference-serp-google-locations-by-country?co-from=github-marketing-api) | `country` |
| [Serp Seznam Languages API](https://www.nexscope.ai/api-docs/seo-dfs-reference-serp-seznam-languages?co-from=github-marketing-api) | — |
| [Serp Seznam Locations API](https://www.nexscope.ai/api-docs/seo-dfs-reference-serp-seznam-locations?co-from=github-marketing-api) | — |
| [Serp Seznam Locations By Country API](https://www.nexscope.ai/api-docs/seo-dfs-reference-serp-seznam-locations-by-country?co-from=github-marketing-api) | `country` |
| [Serp Yahoo Languages API](https://www.nexscope.ai/api-docs/seo-dfs-reference-serp-yahoo-languages?co-from=github-marketing-api) | — |
| [Serp Yahoo Locations API](https://www.nexscope.ai/api-docs/seo-dfs-reference-serp-yahoo-locations?co-from=github-marketing-api) | — |
| [Serp Yahoo Locations By Country API](https://www.nexscope.ai/api-docs/seo-dfs-reference-serp-yahoo-locations-by-country?co-from=github-marketing-api) | `country` |
| [Serp Youtube Languages API](https://www.nexscope.ai/api-docs/seo-dfs-reference-serp-youtube-languages?co-from=github-marketing-api) | — |
| [Serp Youtube Locations API](https://www.nexscope.ai/api-docs/seo-dfs-reference-serp-youtube-locations?co-from=github-marketing-api) | — |
| [Serp Youtube Locations By Country API](https://www.nexscope.ai/api-docs/seo-dfs-reference-serp-youtube-locations-by-country?co-from=github-marketing-api) | `country` |
| [Technology Aggregation Live API](https://www.nexscope.ai/api-docs/seo-dfs-technology-aggregation-live?co-from=github-marketing-api) | `technology` |
| [Technology Statistics API](https://www.nexscope.ai/api-docs/seo-dfs-technology-stats?co-from=github-marketing-api) | `technology` |
| [Technology Summary Live API](https://www.nexscope.ai/api-docs/seo-dfs-technology-summary-live?co-from=github-marketing-api) | `technologies` |

[Back To Catalog](#nexscope-marketing-api-catalog)

<a id="marketing-backlinks"></a>

## Backlinks & Authority

This section lists 15 operations. See [Backlinks Authority](#backlinks-authority) for 5 related operations.

| Operation | Required Fields |
| --- | --- |
| [Page Backlink Composition](https://www.nexscope.ai/api-docs/seo-page-backlink-composition?co-from=github-marketing-api) | `page` |
| [SEO Authority Ranks](https://www.nexscope.ai/api-docs/seo-backlink-authority-ranks?co-from=github-marketing-api) | `targets` |
| [SEO Backlink Anchors](https://www.nexscope.ai/api-docs/seo-backlink-anchors?co-from=github-marketing-api) | `target` |
| [SEO Backlink Competitors](https://www.nexscope.ai/api-docs/seo-backlink-competitors?co-from=github-marketing-api) | `target` |
| [SEO Backlink Domain Intersection](https://www.nexscope.ai/api-docs/seo-backlink-domain-intersection?co-from=github-marketing-api) | `target1`, `target2` |
| [SEO Backlink History](https://www.nexscope.ai/api-docs/seo-backlink-history?co-from=github-marketing-api) | `target`, `fromMonth`, `toMonth` |
| [SEO Backlink New Lost](https://www.nexscope.ai/api-docs/seo-backlink-new-lost?co-from=github-marketing-api) | `target`, `dateFrom`, `dateTo` |
| [SEO Backlink Overview](https://www.nexscope.ai/api-docs/seo-backlink-overview?co-from=github-marketing-api) | `target` |
| [SEO Backlink Page Intersection](https://www.nexscope.ai/api-docs/seo-backlink-page-intersection?co-from=github-marketing-api) | `target1`, `target2` |
| [SEO Backlink Records](https://www.nexscope.ai/api-docs/seo-backlink-records?co-from=github-marketing-api) | `target` |
| [SEO Backlink Timeseries](https://www.nexscope.ai/api-docs/seo-backlink-timeseries?co-from=github-marketing-api) | `target`, `dateFrom`, `dateTo` |
| [SEO Domain Backlink Pages](https://www.nexscope.ai/api-docs/seo-domain-backlink-pages?co-from=github-marketing-api) | `target` |
| [SEO Referring Domains](https://www.nexscope.ai/api-docs/seo-referring-domains?co-from=github-marketing-api) | `target` |
| [SEO Referring Networks](https://www.nexscope.ai/api-docs/seo-referring-networks?co-from=github-marketing-api) | `target` |
| [Target Spam Scores](https://www.nexscope.ai/api-docs/seo-backlink-spam-scores?co-from=github-marketing-api) | `targets` |

[Back To Catalog](#nexscope-marketing-api-catalog)

<a id="backlinks-authority"></a>

## Backlinks Authority

| Operation | Required Fields |
| --- | --- |
| [Bulk Backlink Page Summary API](https://www.nexscope.ai/api-docs/seo-dfs-bulk-backlink-pages?co-from=github-marketing-api) | `targets` |
| [Bulk Backlinks API](https://www.nexscope.ai/api-docs/seo-dfs-bulk-backlinks?co-from=github-marketing-api) | `targets` |
| [Bulk New and Lost Backlinks API](https://www.nexscope.ai/api-docs/seo-dfs-bulk-new-lost-backlinks?co-from=github-marketing-api) | `targets` |
| [Bulk New and Lost Referring Domains API](https://www.nexscope.ai/api-docs/seo-dfs-bulk-new-lost-referring-domains?co-from=github-marketing-api) | `targets` |
| [Bulk Referring Domains API](https://www.nexscope.ai/api-docs/seo-dfs-bulk-referring-domains?co-from=github-marketing-api) | `targets` |

[Back To Catalog](#nexscope-marketing-api-catalog)

<a id="marketing-ai-search"></a>

## AI Visibility

| Operation | Required Fields |
| --- | --- |
| [AI Keyword Search Volume Estimates](https://www.nexscope.ai/api-docs/seo-ai-keyword-volume?co-from=github-marketing-api) | `keywords` |
| [AI Search Citation Sample](https://www.nexscope.ai/api-docs/seo-ai-search-citation-sample?co-from=github-marketing-api) | `prompt` |
| [SEO AI Mention Deltas](https://www.nexscope.ai/api-docs/seo-ai-mention-deltas?co-from=github-marketing-api) | `target`, `dateFrom`, `dateTo`, `groupRange` |
| [SEO AI Mention History](https://www.nexscope.ai/api-docs/seo-ai-mention-history?co-from=github-marketing-api) | `target`, `fromMonth`, `toMonth` |
| [SEO AI Mention New Lost](https://www.nexscope.ai/api-docs/seo-ai-mention-new-lost?co-from=github-marketing-api) | `target`, `dateFrom`, `dateTo`, `groupRange` |
| [SEO AI Mention Records](https://www.nexscope.ai/api-docs/seo-ai-mention-records?co-from=github-marketing-api) | `target` |
| [SEO AI Target Comparison](https://www.nexscope.ai/api-docs/seo-ai-target-comparison?co-from=github-marketing-api) | `groups` |
| [SEO AI Target Metrics](https://www.nexscope.ai/api-docs/seo-ai-target-metrics?co-from=github-marketing-api) | `target` |
| [SEO AI Top Brand Categories](https://www.nexscope.ai/api-docs/seo-ai-top-brand-categories?co-from=github-marketing-api) | `target` |
| [SEO AI Top Cited Domains](https://www.nexscope.ai/api-docs/seo-ai-top-cited-domains?co-from=github-marketing-api) | `target` |
| [SEO AI Top Cited Pages](https://www.nexscope.ai/api-docs/seo-ai-top-cited-pages?co-from=github-marketing-api) | `target` |
| [SEO AI Top Mentioned Brands](https://www.nexscope.ai/api-docs/seo-ai-top-mentioned-brands?co-from=github-marketing-api) | `target` |
| [SEO Model Answer Observation](https://www.nexscope.ai/api-docs/seo-model-answer-observation?co-from=github-marketing-api) | `prompt` |

[Back To Catalog](#nexscope-marketing-api-catalog)

<a id="marketing-ads"></a>

## Ad Intelligence

| Operation | Required Fields |
| --- | --- |
| [SEO Ad Audience Estimate](https://www.nexscope.ai/api-docs/seo-ad-audience-estimate?co-from=github-marketing-api) | `ageBands`, `gender`, `bidUsd`, `dailyBudgetUsd` |
| [SEO Ad Transparency Search](https://www.nexscope.ai/api-docs/seo-ad-transparency-search?co-from=github-marketing-api) | `target` |
| [SEO Advertiser Search](https://www.nexscope.ai/api-docs/seo-advertiser-search?co-from=github-marketing-api) | `query` |
| [SEO Keyword Ad Traffic Forecast](https://www.nexscope.ai/api-docs/seo-keyword-ad-traffic-forecast?co-from=github-marketing-api) | `keywords`, `bidUsd`, `dateFrom`, `dateTo` |
| [SEO Paid Keywords](https://www.nexscope.ai/api-docs/seo-paid-keywords?co-from=github-marketing-api) | `target` |
| [SEO Search Ad Samples](https://www.nexscope.ai/api-docs/seo-search-ad-samples?co-from=github-marketing-api) | `keyword` |

[Back To Catalog](#nexscope-marketing-api-catalog)

<a id="marketing-reputation"></a>

## Reviews & Reputation

| Operation | Required Fields |
| --- | --- |
| [Google Business Extended Reviews](https://www.nexscope.ai/api-docs/seo-google-business-extended-reviews?co-from=github-marketing-api) | See input rules |
| [Google Business Profile](https://www.nexscope.ai/api-docs/seo-google-business-info?co-from=github-marketing-api) | See input rules |
| [Google Business Reviews](https://www.nexscope.ai/api-docs/seo-google-business-reviews?co-from=github-marketing-api) | See input rules |
| [Google Business Updates](https://www.nexscope.ai/api-docs/seo-google-business-updates?co-from=github-marketing-api) | See input rules |
| [Google Hotel Info](https://www.nexscope.ai/api-docs/seo-google-hotel-info?co-from=github-marketing-api) | `hotelIdentifier`, `locationCode`, `checkIn`, `checkOut`, `adults`, `currency` |
| [Google Hotels Search](https://www.nexscope.ai/api-docs/seo-google-hotels-search?co-from=github-marketing-api) | `keyword`, `locationCode`, `checkIn`, `checkOut`, `adults`, `currency` |
| [Google Shopping Reviews](https://www.nexscope.ai/api-docs/seo-shopping-reviews?co-from=github-marketing-api) | `task_id`, `productRef` |
| [Tripadvisor Reviews](https://www.nexscope.ai/api-docs/seo-tripadvisor-reviews?co-from=github-marketing-api) | `urlPath`, `locationCode` |
| [Tripadvisor Search](https://www.nexscope.ai/api-docs/seo-tripadvisor-search?co-from=github-marketing-api) | `keyword`, `locationCode` |
| [Trustpilot Business Search](https://www.nexscope.ai/api-docs/seo-trustpilot-search?co-from=github-marketing-api) | `keyword` |
| [Trustpilot Reviews](https://www.nexscope.ai/api-docs/seo-trustpilot-reviews?co-from=github-marketing-api) | `domain` |

[Back To Catalog](#nexscope-marketing-api-catalog)

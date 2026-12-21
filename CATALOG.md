---
title: PerkScout offer catalog
description: Browse developer offers and eligibility.
type: index
date: 2026-11-06
---

# PerkScout offer catalog

[Home](README.md) · [Offer data](data/resources.json) · [Search and fetch audit](AUDIT.md)

## Browse

| By company and product | By tool or task |
|---|---|
| [Provider index](#providers) | [Task index](#tasks) |

[Browse by conditions](#browse-by-conditions) · [Subscription perks](#subscription-perks) · [Cloud credits](#cloud-credits) · [Pending review](#pending-review) · [No confirmed free offer](#no-confirmed-free-offer) · [Retired](#retired-offers) · [Audit coverage](AUDIT.md)

For agents: read [canonical JSON](data/resources.json) or run `python scripts/build.py --query --provider Google --client "Antigravity CLI"` for currently reviewed matches.

## How to read this list

Subscription perks require a paid plan. For bundled API credits, card requirements refer to the additional API account. Product credits are usable only as described in each offer. Free access and signup conditions are independent. Ongoing free access can still require registration, have rate limits, or restrict eligible regions. Unknown means not confirmed, not unrestricted.

Verified means the core offer was reviewed in official material on the listed date; it does not mean we tested signup or API calls. When regenerated, entries move to pending review after 90 days or on a documented end date, whichever comes first. Credits from different providers are not directly comparable. Read the details before enabling billing or paid fallbacks.

78 reviewed offers; 2 pending; 13 with no confirmed free offer; 1 retired. A provider may offer more than one distinct free route.

## Providers

| Provider | Product | Offers and review status |
|---|---|---|
| <a id="provider-ahrefs"></a>Ahrefs | Ahrefs API | [Ahrefs API test queries](#ahrefs-test) (paid subscription required) |
| <a id="provider-algolia"></a>Algolia | Algolia | [Algolia Free Plan](#algolia) |
| <a id="provider-andi"></a>Andi | Andi Search API | [Andi Search API](#andi) |
| <a id="provider-anthropic"></a>Anthropic | Claude | [Claude Max and Ultra API credits](#claude-individual-api) (paid subscription required) · [Claude Team API credits](#claude-team-api) (paid subscription required) |
|  | Claude API | [Claude Web Search](#claude-search) (no confirmed free offer) |
| <a id="provider-apify"></a>Apify | Apify | [Apify](#apify) |
| <a id="provider-baidu"></a>Baidu | AI Search | [Baidu AI Search](#baidu-search) (pending review) |
| <a id="provider-bocha"></a>Bocha | Bocha Search API | [Bocha (博查)](#bocha) |
| <a id="provider-brave"></a>Brave | Brave Search API | [Brave Search API](#brave) |
| <a id="provider-bright-data"></a>Bright Data | Account free tier | [Bright Data shared account credits](#brightdata) |
| <a id="provider-browse-ai"></a>Browse AI | Browse AI | [Browse AI](#browse-ai) |
| <a id="provider-browser-use"></a>Browser Use | Browser Use Cloud | [Browser Use Cloud](#browser-use) |
| <a id="provider-browserbase"></a>Browserbase | Browserbase | [Browserbase Free Plan](#browserbase) |
| <a id="provider-browserbeam"></a>Browserbeam | Browserbeam | [Browserbeam](#browserbeam) |
| <a id="provider-browserless"></a>Browserless | Browserless | [Browserless](#browserless) |
| <a id="provider-builtwith"></a>BuiltWith | BuiltWith API | [BuiltWith Free API](#builtwith) |
| <a id="provider-ceramic"></a>Ceramic | Ceramic Search | [Ceramic Search](#ceramic) |
| <a id="provider-cloudflare"></a>Cloudflare | Browser Run | [Cloudflare Browser Run](#cloudflare-browser-run) |
| <a id="provider-consensus"></a>Consensus | Consensus API | [Consensus API](#consensus) |
| <a id="provider-deepseek"></a>DeepSeek | DeepSeek API | [DeepSeek Search and Fetch](#deepseek-search) (no confirmed free offer) |
| <a id="provider-exa"></a>Exa | Exa | [Exa](#exa) |
| <a id="provider-fal.ai"></a>fal.ai | fal.ai | [fal Startup Program](#fal) |
| <a id="provider-felo"></a>Felo | Felo API | [Felo v2 search-grounded chat and web extraction](#felo-api) |
| <a id="provider-firecrawl"></a>Firecrawl | Firecrawl | [Firecrawl](#firecrawl) |
| <a id="provider-google"></a>Google | Gemini API | [Gemini Flash free-tier grounding](#gemini-grounding-free) · [Gemini Google Search grounding](#gemini-grounding) · [Google Gemini API](#gemini) |
|  | Google AI Pro | [Google AI Pro monthly developer credits](#google-ai-pro-cloud-credit) (paid subscription required) |
|  | Google AI Ultra | [Google AI Ultra 20x developer credits](#google-ai-ultra-20x) (paid subscription required) · [Google AI Ultra 5x developer credits](#google-ai-ultra-5x) (paid subscription required) · [Google AI Ultra third-party coding agent pilot](#google-ai-ultra-agent-pilot) (paid subscription required) |
|  | Google Cloud | [Google Cloud welcome credit](#google-cloud-welcome) |
|  | Programmable Search Engine | [Google Custom Search JSON API](#google-cse) |
|  | YouTube | [YouTube Data API v3](#youtube) |
| <a id="provider-hyperbrowser"></a>Hyperbrowser | Hyperbrowser | [Hyperbrowser](#hyperbrowser) |
| <a id="provider-jina-ai"></a>Jina AI | Reader | [Jina Reader (no key)](#jina-reader) |
|  | Search Foundation | [Jina Search Foundation (free key)](#jina-key) |
| <a id="provider-keenable"></a>Keenable | Keenable Search API | [Keenable Search API](#keenable) · [Keenable keyless access](#keenable-keyless) |
| <a id="provider-kernel"></a>Kernel | Kernel | [Kernel](#kernel) |
| <a id="provider-lightpanda"></a>Lightpanda | Lightpanda Cloud | [Lightpanda Cloud](#lightpanda) |
| <a id="provider-liner"></a>Liner | Liner Search API | [Liner Search API](#liner) (no confirmed free offer) |
| <a id="provider-linkup"></a>Linkup | Linkup | [Linkup](#linkup) |
| <a id="provider-llmlayer"></a>LLMLayer | LLMLayer | [LLMLayer](#llmlayer) |
| <a id="provider-lovable"></a>Lovable | Lovable | [Lovable referral rewards](#lovable-referral) · [Lovable workspace grants](#lovable-workspace-grants) |
| <a id="provider-manus"></a>Manus | Manus | [Manus daily credits](#manus-daily) · [Manus signup credits](#manus-signup) |
| <a id="provider-meilisearch"></a>Meilisearch | Meilisearch Cloud | [Meilisearch Cloud](#meilisearch) |
| <a id="provider-meta"></a>Meta | Meta Muse | [Meta Muse Power and Max](#meta-muse-paid) (paid subscription required) · [Meta Muse free weekly usage](#meta-muse-free) |
| <a id="provider-microsoft"></a>Microsoft | Bing Search APIs | [Bing Search APIs](#bing-search) (retired) |
| <a id="provider-mistral-ai"></a>Mistral AI | Mistral Agents API | [Mistral Websearch](#mistral-search) (no confirmed free offer) |
| <a id="provider-moonshot-ai"></a>Moonshot AI | Kimi API | [Kimi API first top-up voucher](#kimi-trial) · [Kimi Web Search](#kimi-search) (no confirmed free offer) |
| <a id="provider-nimble"></a>Nimble | Nimble | [Nimble](#nimble) |
| <a id="provider-octoparse"></a>Octoparse | Octoparse | [Octoparse](#octoparse) (no confirmed free offer) |
| <a id="provider-openai"></a>OpenAI | ChatGPT | [ChatGPT Adobe plugin promotion](#chatgpt-adobe-promo) (paid subscription required) · [ChatGPT Business API credits](#chatgpt-business-api) (paid subscription required) · [ChatGPT Pro API credits](#chatgpt-pro-api) (paid subscription required) |
|  | Codex for Open Source | [OpenAI Codex for Open Source](#openai-codex-for-oss) |
|  | OpenAI API | [OpenAI Web Search](#openai-search) (no confirmed free offer) |
| <a id="provider-openrouter"></a>OpenRouter | OpenRouter API | [OpenRouter Web Search](#openrouter-search) (no confirmed free offer) · [OpenRouter free models](#openrouter) |
| <a id="provider-outcrawl"></a>Outcrawl | Outcrawl | [Outcrawl](#outcrawl) |
| <a id="provider-oxylabs"></a>Oxylabs | Web API | [Oxylabs Web API](#oxylabs) |
| <a id="provider-parallel"></a>Parallel | Parallel Developer API | [Parallel Developer API](#parallel) |
|  | Parallel Personal MCP | [Parallel Personal MCP](#parallel-mcp) |
| <a id="provider-perplexity"></a>Perplexity | Search API | [Perplexity Search API](#perplexity) (no confirmed free offer) |
| <a id="provider-scraperapi"></a>ScraperAPI | ScraperAPI | [ScraperAPI](#scraperapi) |
| <a id="provider-scrapingbee"></a>ScrapingBee | ScrapingBee | [ScrapingBee](#scrapingbee) |
| <a id="provider-search1api"></a>Search1API | Search1API | [Search1API](#search1) |
| <a id="provider-searchx"></a>SearchX | SearchX | [SearchX](#searchx) |
| <a id="provider-searlo"></a>Searlo | Searlo | [Searlo](#searlo) |
| <a id="provider-serpapi"></a>SerpApi | SerpApi | [SerpApi](#serpapi) |
| <a id="provider-serper"></a>Serper | Serper | [Serper](#serper) |
| <a id="provider-tavily"></a>Tavily | Tavily | [Tavily](#tavily) |
| <a id="provider-tencent-cloud"></a>Tencent Cloud | Web Search API | [Tencent Yuanbao Search / WSA](#tencent-search) (no confirmed free offer) |
| <a id="provider-tinyfish"></a>TinyFish | TinyFetch | [TinyFish TinyFetch](#tinyfetch) |
|  | TinySearch | [TinyFish TinySearch](#tinysearch) |
| <a id="provider-unifuncs"></a>UniFuncs | UniFuncs | [UniFuncs](#unifuncs) (no confirmed free offer) |
| <a id="provider-unsearch"></a>UnSearch | UnSearch | [UnSearch](#unsearch) |
| <a id="provider-volcengine"></a>Volcengine | Doubao Search | [Doubao Search (豆包搜索)](#doubao-search) |
| <a id="provider-voyage-ai"></a>Voyage AI | Voyage AI API | [Voyage AI retrieval models](#voyage-ai) |
| <a id="provider-webpeel"></a>WebPeel | WebPeel | [WebPeel](#webpeel) (pending review) |
| <a id="provider-xai"></a>xAI | Grok Bot | [Grok Bot referral credits](#grok-bot-referral) (paid subscription required) · [Grok Bot with legacy Cursor / Grok Build](#grok-bot-build) (paid subscription required) |
|  | xAI API | [xAI Web Search](#xai-search) (no confirmed free offer) |
| <a id="provider-you.com"></a>You.com | You.com API | [You.com API signup credits](#you-signup) |
|  | You.com MCP | [You.com free MCP](#you) |
| <a id="provider-zhipu-ai"></a>Zhipu AI | BigModel API | [GLM Web Search](#glm-search) (no confirmed free offer) · [Zhipu GLM-4.7-Flash](#glm-flash) |
| <a id="provider-zyte"></a>Zyte | Zyte API | [Zyte API](#zyte) |

## Tasks

[Web Search](#web-search) · [Web Scraping](#web-scraping) · [URL Fetch](#url-fetch) · [Browser Infrastructure](#browser-infrastructure) · [Site Search](#site-search) · [Web Data](#web-data) · [LLM](#llm) · [Multimodal](#multimodal) · [Embeddings](#embeddings) · [Developer Tools](#developer-tools)

## Web Search

- [Andi Search API](#andi)
- [Baidu AI Search](#baidu-search) (pending review)
- [Bing Search APIs](#bing-search) (retired)
- [Bocha (博查)](#bocha)
- [Brave Search API](#brave)
- [Bright Data shared account credits](#brightdata)
- [Browserbase Free Plan](#browserbase)
- [Ceramic Search](#ceramic)
- [Claude Web Search](#claude-search) (no confirmed free offer)
- [Consensus API](#consensus)
- [DeepSeek Search and Fetch](#deepseek-search) (no confirmed free offer)
- [Doubao Search (豆包搜索)](#doubao-search)
- [Exa](#exa)
- [Felo v2 search-grounded chat and web extraction](#felo-api)
- [Firecrawl](#firecrawl)
- [GLM Web Search](#glm-search) (no confirmed free offer)
- [Gemini Flash free-tier grounding](#gemini-grounding-free)
- [Gemini Google Search grounding](#gemini-grounding)
- [Google Custom Search JSON API](#google-cse)
- [Jina Search Foundation (free key)](#jina-key)
- [Keenable Search API](#keenable)
- [Keenable keyless access](#keenable-keyless)
- [Kimi Web Search](#kimi-search) (no confirmed free offer)
- [LLMLayer](#llmlayer)
- [Liner Search API](#liner) (no confirmed free offer)
- [Linkup](#linkup)
- [Mistral Websearch](#mistral-search) (no confirmed free offer)
- [Nimble](#nimble)
- [OpenAI Web Search](#openai-search) (no confirmed free offer)
- [OpenRouter Web Search](#openrouter-search) (no confirmed free offer)
- [Outcrawl](#outcrawl)
- [Oxylabs Web API](#oxylabs)
- [Parallel Developer API](#parallel)
- [Parallel Personal MCP](#parallel-mcp)
- [Perplexity Search API](#perplexity) (no confirmed free offer)
- [ScraperAPI](#scraperapi)
- [ScrapingBee](#scrapingbee)
- [Search1API](#search1)
- [SearchX](#searchx)
- [Searlo](#searlo)
- [SerpApi](#serpapi)
- [Serper](#serper)
- [Tavily](#tavily)
- [Tencent Yuanbao Search / WSA](#tencent-search) (no confirmed free offer)
- [TinyFish TinySearch](#tinysearch)
- [UnSearch](#unsearch)
- [UniFuncs](#unifuncs) (no confirmed free offer)
- [You.com API signup credits](#you-signup)
- [You.com free MCP](#you)
- [YouTube Data API v3](#youtube)
- [xAI Web Search](#xai-search) (no confirmed free offer)

## Web Scraping

- [Algolia Free Plan](#algolia)
- [Apify](#apify)
- [Bright Data shared account credits](#brightdata)
- [Browse AI](#browse-ai)
- [Browserbase Free Plan](#browserbase)
- [Browserbeam](#browserbeam)
- [Browserless](#browserless)
- [Cloudflare Browser Run](#cloudflare-browser-run)
- [DeepSeek Search and Fetch](#deepseek-search) (no confirmed free offer)
- [Exa](#exa)
- [Firecrawl](#firecrawl)
- [Hyperbrowser](#hyperbrowser)
- [Jina Reader (no key)](#jina-reader)
- [Jina Search Foundation (free key)](#jina-key)
- [Keenable Search API](#keenable)
- [Keenable keyless access](#keenable-keyless)
- [LLMLayer](#llmlayer)
- [Linkup](#linkup)
- [Nimble](#nimble)
- [Octoparse](#octoparse) (no confirmed free offer)
- [Outcrawl](#outcrawl)
- [Oxylabs Web API](#oxylabs)
- [Parallel Personal MCP](#parallel-mcp)
- [ScraperAPI](#scraperapi)
- [ScrapingBee](#scrapingbee)
- [Search1API](#search1)
- [SearchX](#searchx)
- [Tavily](#tavily)
- [TinyFish TinyFetch](#tinyfetch)
- [UniFuncs](#unifuncs) (no confirmed free offer)
- [WebPeel](#webpeel) (pending review)
- [You.com API signup credits](#you-signup)
- [Zyte API](#zyte)

## URL Fetch

- [Andi Search API](#andi)
- [Bright Data shared account credits](#brightdata)
- [Browse AI](#browse-ai)
- [Browserbase Free Plan](#browserbase)
- [Browserbeam](#browserbeam)
- [Browserless](#browserless)
- [Cloudflare Browser Run](#cloudflare-browser-run)
- [DeepSeek Search and Fetch](#deepseek-search) (no confirmed free offer)
- [Exa](#exa)
- [Felo v2 search-grounded chat and web extraction](#felo-api)
- [Firecrawl](#firecrawl)
- [Hyperbrowser](#hyperbrowser)
- [Jina Reader (no key)](#jina-reader)
- [Jina Search Foundation (free key)](#jina-key)
- [Keenable Search API](#keenable)
- [Keenable keyless access](#keenable-keyless)
- [LLMLayer](#llmlayer)
- [Linkup](#linkup)
- [Nimble](#nimble)
- [Outcrawl](#outcrawl)
- [Oxylabs Web API](#oxylabs)
- [Parallel Developer API](#parallel)
- [Parallel Personal MCP](#parallel-mcp)
- [ScraperAPI](#scraperapi)
- [ScrapingBee](#scrapingbee)
- [Search1API](#search1)
- [SearchX](#searchx)
- [TinyFish TinyFetch](#tinyfetch)
- [UniFuncs](#unifuncs) (no confirmed free offer)
- [WebPeel](#webpeel) (pending review)
- [You.com API signup credits](#you-signup)
- [Zyte API](#zyte)

## Browser Infrastructure

- [Apify](#apify)
- [Bright Data shared account credits](#brightdata)
- [Browser Use Cloud](#browser-use)
- [Browserbase Free Plan](#browserbase)
- [Browserbeam](#browserbeam)
- [Browserless](#browserless)
- [Cloudflare Browser Run](#cloudflare-browser-run)
- [Hyperbrowser](#hyperbrowser)
- [Kernel](#kernel)
- [Lightpanda Cloud](#lightpanda)
- [Outcrawl](#outcrawl)
- [Oxylabs Web API](#oxylabs)

## Site Search

- [Algolia Free Plan](#algolia)
- [Meilisearch Cloud](#meilisearch)

## Web Data

- [Ahrefs API test queries](#ahrefs-test) (paid subscription required)
- [BuiltWith Free API](#builtwith)

## LLM

- [ChatGPT Business API credits](#chatgpt-business-api) (paid subscription required)
- [ChatGPT Pro API credits](#chatgpt-pro-api) (paid subscription required)
- [Claude Max and Ultra API credits](#claude-individual-api) (paid subscription required)
- [Claude Team API credits](#claude-team-api) (paid subscription required)
- [Claude Web Search](#claude-search) (no confirmed free offer)
- [Felo v2 search-grounded chat and web extraction](#felo-api)
- [GLM Web Search](#glm-search) (no confirmed free offer)
- [Gemini Flash free-tier grounding](#gemini-grounding-free)
- [Gemini Google Search grounding](#gemini-grounding)
- [Google AI Pro monthly developer credits](#google-ai-pro-cloud-credit) (paid subscription required)
- [Google AI Ultra 20x developer credits](#google-ai-ultra-20x) (paid subscription required)
- [Google AI Ultra 5x developer credits](#google-ai-ultra-5x) (paid subscription required)
- [Google AI Ultra third-party coding agent pilot](#google-ai-ultra-agent-pilot) (paid subscription required)
- [Google Gemini API](#gemini)
- [Kimi API first top-up voucher](#kimi-trial)
- [Kimi Web Search](#kimi-search) (no confirmed free offer)
- [Mistral Websearch](#mistral-search) (no confirmed free offer)
- [OpenAI Codex for Open Source](#openai-codex-for-oss)
- [OpenAI Web Search](#openai-search) (no confirmed free offer)
- [OpenRouter Web Search](#openrouter-search) (no confirmed free offer)
- [OpenRouter free models](#openrouter)
- [Zhipu GLM-4.7-Flash](#glm-flash)
- [xAI Web Search](#xai-search) (no confirmed free offer)

## Multimodal

- [ChatGPT Business API credits](#chatgpt-business-api) (paid subscription required)
- [ChatGPT Pro API credits](#chatgpt-pro-api) (paid subscription required)
- [Claude Max and Ultra API credits](#claude-individual-api) (paid subscription required)
- [Claude Team API credits](#claude-team-api) (paid subscription required)
- [Google AI Pro monthly developer credits](#google-ai-pro-cloud-credit) (paid subscription required)
- [Google AI Ultra 20x developer credits](#google-ai-ultra-20x) (paid subscription required)
- [Google AI Ultra 5x developer credits](#google-ai-ultra-5x) (paid subscription required)
- [Google Gemini API](#gemini)
- [Voyage AI retrieval models](#voyage-ai)
- [fal Startup Program](#fal)

## Embeddings

- [Jina Search Foundation (free key)](#jina-key)
- [Voyage AI retrieval models](#voyage-ai)

## Subscription Perks

- [Ahrefs API test queries](#ahrefs-test) (paid subscription required)
- [ChatGPT Adobe plugin promotion](#chatgpt-adobe-promo) (paid subscription required)
- [ChatGPT Business API credits](#chatgpt-business-api) (paid subscription required)
- [ChatGPT Pro API credits](#chatgpt-pro-api) (paid subscription required)
- [Claude Max and Ultra API credits](#claude-individual-api) (paid subscription required)
- [Claude Team API credits](#claude-team-api) (paid subscription required)
- [Google AI Pro monthly developer credits](#google-ai-pro-cloud-credit) (paid subscription required)
- [Google AI Ultra 20x developer credits](#google-ai-ultra-20x) (paid subscription required)
- [Google AI Ultra 5x developer credits](#google-ai-ultra-5x) (paid subscription required)
- [Google AI Ultra third-party coding agent pilot](#google-ai-ultra-agent-pilot) (paid subscription required)
- [Grok Bot referral credits](#grok-bot-referral) (paid subscription required)
- [Grok Bot with legacy Cursor / Grok Build](#grok-bot-build) (paid subscription required)
- [Meta Muse Power and Max](#meta-muse-paid) (paid subscription required)

## Cloud Credits

- [Google AI Pro monthly developer credits](#google-ai-pro-cloud-credit) (paid subscription required)
- [Google AI Ultra 20x developer credits](#google-ai-ultra-20x) (paid subscription required)
- [Google AI Ultra 5x developer credits](#google-ai-ultra-5x) (paid subscription required)
- [Google Cloud welcome credit](#google-cloud-welcome)

## Developer Tools

- [ChatGPT Adobe plugin promotion](#chatgpt-adobe-promo) (paid subscription required)
- [Google AI Ultra third-party coding agent pilot](#google-ai-ultra-agent-pilot) (paid subscription required)
- [Grok Bot referral credits](#grok-bot-referral) (paid subscription required)
- [Grok Bot with legacy Cursor / Grok Build](#grok-bot-build) (paid subscription required)
- [Lovable referral rewards](#lovable-referral)
- [Lovable workspace grants](#lovable-workspace-grants)
- [Manus daily credits](#manus-daily)
- [Manus signup credits](#manus-signup)
- [Meta Muse Power and Max](#meta-muse-paid) (paid subscription required)
- [Meta Muse free weekly usage](#meta-muse-free)
- [OpenAI Codex for Open Source](#openai-codex-for-oss)

## Browse by conditions

These views link to the same canonical offers; they do not maintain separate quotas.

- **No registration:** [Jina Reader (no key)](#jina-reader), [You.com free MCP](#you), [Parallel Personal MCP](#parallel-mcp), [Keenable keyless access](#keenable-keyless)
- **No additional card required for this offer:** [Tavily](#tavily), [Exa](#exa), [Firecrawl](#firecrawl), [Jina Reader (no key)](#jina-reader), [Google Gemini API](#gemini), [SearchX](#searchx), [UnSearch](#unsearch), [Nimble](#nimble), [You.com free MCP](#you), [Bright Data shared account credits](#brightdata), [Searlo](#searlo), [SerpApi](#serpapi), [Serper](#serper), [LLMLayer](#llmlayer), [Google Custom Search JSON API](#google-cse), [You.com API signup credits](#you-signup), [Parallel Personal MCP](#parallel-mcp), [Keenable Search API](#keenable), [Keenable keyless access](#keenable-keyless), [Search1API](#search1), [Gemini Flash free-tier grounding](#gemini-grounding-free), [Ceramic Search](#ceramic), [TinyFish TinySearch](#tinysearch), [TinyFish TinyFetch](#tinyfetch), [Browserbeam](#browserbeam), [Apify](#apify), [ScrapingBee](#scrapingbee), [ScraperAPI](#scraperapi), [Browserless](#browserless), [Browse AI](#browse-ai), [Cloudflare Browser Run](#cloudflare-browser-run), [Algolia Free Plan](#algolia), [Meilisearch Cloud](#meilisearch), [Google AI Ultra third-party coding agent pilot](#google-ai-ultra-agent-pilot) (paid subscription required), [ChatGPT Pro API credits](#chatgpt-pro-api) (paid subscription required), [ChatGPT Business API credits](#chatgpt-business-api) (paid subscription required), [Claude Max and Ultra API credits](#claude-individual-api) (paid subscription required), [Claude Team API credits](#claude-team-api) (paid subscription required), [Outcrawl](#outcrawl)
- **Ongoing free access:** [Jina Reader (no key)](#jina-reader), [Google Gemini API](#gemini), [OpenRouter free models](#openrouter), [Zhipu GLM-4.7-Flash](#glm-flash), [Parallel Personal MCP](#parallel-mcp), [Keenable keyless access](#keenable-keyless), [TinyFish TinySearch](#tinysearch), [TinyFish TinyFetch](#tinyfetch), [Browserbase Free Plan](#browserbase), [BuiltWith Free API](#builtwith), [Ahrefs API test queries](#ahrefs-test) (paid subscription required)
- **Recurring allowance:** [Tavily](#tavily), [Exa](#exa), [Firecrawl](#firecrawl), [Google AI Pro monthly developer credits](#google-ai-pro-cloud-credit) (paid subscription required), [SearchX](#searchx), [UnSearch](#unsearch), [Nimble](#nimble), [You.com free MCP](#you), [Parallel Developer API](#parallel), [Linkup](#linkup), [Bright Data shared account credits](#brightdata), [Brave Search API](#brave), [YouTube Data API v3](#youtube), [SerpApi](#serpapi), [Google Custom Search JSON API](#google-cse), [Keenable Search API](#keenable), [Gemini Google Search grounding](#gemini-grounding), [Gemini Flash free-tier grounding](#gemini-grounding-free), [Apify](#apify), [Browserless](#browserless), [Kernel](#kernel), [Browse AI](#browse-ai), [Lightpanda Cloud](#lightpanda), [Cloudflare Browser Run](#cloudflare-browser-run), [Doubao Search (豆包搜索)](#doubao-search), [Algolia Free Plan](#algolia), [Consensus API](#consensus), [Google AI Ultra 5x developer credits](#google-ai-ultra-5x) (paid subscription required), [Google AI Ultra 20x developer credits](#google-ai-ultra-20x) (paid subscription required), [ChatGPT Pro API credits](#chatgpt-pro-api) (paid subscription required), [ChatGPT Business API credits](#chatgpt-business-api) (paid subscription required), [Claude Max and Ultra API credits](#claude-individual-api) (paid subscription required), [Claude Team API credits](#claude-team-api) (paid subscription required), [Lovable workspace grants](#lovable-workspace-grants), [Grok Bot with legacy Cursor / Grok Build](#grok-bot-build) (paid subscription required), [Meta Muse free weekly usage](#meta-muse-free), [Meta Muse Power and Max](#meta-muse-paid) (paid subscription required), [Manus daily credits](#manus-daily), [Outcrawl](#outcrawl)
- **One-time trial:** [Jina Search Foundation (free key)](#jina-key), [Bocha (博查)](#bocha), [Searlo](#searlo), [Serper](#serper), [LLMLayer](#llmlayer), [You.com API signup credits](#you-signup), [Search1API](#search1), [Ceramic Search](#ceramic), [Browserbeam](#browserbeam), [ScrapingBee](#scrapingbee), [ScraperAPI](#scraperapi), [Browser Use Cloud](#browser-use), [Hyperbrowser](#hyperbrowser), [Zyte API](#zyte), [Oxylabs Web API](#oxylabs), [Andi Search API](#andi), [Meilisearch Cloud](#meilisearch), [Voyage AI retrieval models](#voyage-ai), [Google AI Ultra third-party coding agent pilot](#google-ai-ultra-agent-pilot) (paid subscription required), [Google Cloud welcome credit](#google-cloud-welcome), [Manus signup credits](#manus-signup)
- **Application / promotion:** [fal Startup Program](#fal), [Kimi API first top-up voucher](#kimi-trial), [Felo v2 search-grounded chat and web extraction](#felo-api), [OpenAI Codex for Open Source](#openai-codex-for-oss), [Lovable referral rewards](#lovable-referral), [Grok Bot referral credits](#grok-bot-referral) (paid subscription required), [ChatGPT Adobe plugin promotion](#chatgpt-adobe-promo) (paid subscription required)

## Offer details

<a id="tavily"></a>

### Tavily

- Reported allowance: $0 plan: 1,000 credits/month; resets on the first day of the month.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Not confirmed; consult provider signup and regional terms.
- Overage: Free-plan requests stop until reset or upgrade.
- Notes: Search, extract and crawl share credits; request costs vary by operation.
- Official sources: [Source 1](https://www.tavily.com/pricing)

<a id="exa"></a>

### Exa

- Reported allowance: $10/month plus a one-time $10 onboarding bonus.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Not confirmed; consult provider signup and regional terms.
- Overage: Not confirmed; check billing settings before enabling paid usage.
- Notes: Search and content retrieval; do not convert dollar credits to a universal request count.
- Official sources: [Source 1](https://exa.ai/pricing)

<a id="firecrawl"></a>

### Firecrawl

- Reported allowance: 1,000 credits/month: up to 500 searches or 1,000 scraped pages.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Not confirmed; consult provider signup and regional terms.
- Overage: Not confirmed; check billing settings before enabling paid usage.
- Notes: Free plan lists two concurrent requests; operations share the same balance.
- Official sources: [Source 1](https://www.firecrawl.dev/pricing)

<a id="jina-reader"></a>

### Jina Reader (no key)

- Reported allowance: 20 requests/minute without an API key.
- Reported offer type: Ongoing free access
- Registration: Not required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Not confirmed; consult provider signup and regional terms.
- Overage: Rate limits apply; anonymous access has no payment method attached.
- Notes: Hosted URL-to-text API. Rate-limited, not unlimited. Key-based products have separate balances.
- Official sources: [Source 1](https://jina.ai/reader/)

<a id="jina-key"></a>

### Jina Search Foundation (free key)

- Reported allowance: New keys include 10M free tokens shared across products; expiry not confirmed.
- Reported offer type: One-time trial
- Registration: Unknown; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: Not confirmed; consult provider signup and regional terms.
- Overage: Not confirmed; check billing settings before enabling paid usage.
- Notes: Reader: 500 RPM; search: 100 RPM; embeddings: 100 RPM and 100K TPM. These are rate ceilings, not recurring token grants. Includes reranking; image embeddings depend on the chosen model.
- Official sources: [Source 1](https://jina.ai/reader/)

<a id="gemini"></a>

### Google Gemini API

- Reported allowance: Free input/output for selected models, subject to model-specific quotas.
- Reported offer type: Ongoing free access
- Registration: Required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Not confirmed; consult provider signup and regional terms.
- Overage: Free-tier quotas apply; enabling billing changes applicable rates.
- Notes: Google account/project required. Supported regions, age restrictions and model availability apply. Free-tier content may be used to improve products. Multimodal input support does not mean every image/audio/video generation API is free.
- Official sources: [Source 1](https://ai.google.dev/gemini-api/docs/pricing), [Source 2](https://ai.google.dev/gemini-api/docs/billing)

<a id="google-ai-pro-cloud-credit"></a>

### Google AI Pro monthly developer credits

- Cataloged clients: Antigravity CLI
- Reported allowance: Google AI Pro subscription required. USD 10 in Google Cloud credits per month, each grant valid for one year.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: Link an active Google AI Pro subscription to your Google Developer Profile. Family sharing excludes this benefit. Claim it in My Benefits and apply it to one Cloud Billing account. Automatic application requires a valid payment method.
- Overage: Gemini API Prepay requires a positive prepaid balance. Eligible credits are used first. Further usage can consume prepaid funds or incur postpaid charges.
- Notes: Monthly grants follow the first activation date. In Antigravity, a Gemini API key can fund local Gemini chats on desktop v2.38.0+ or CLI sessions using the Gemini provider. It does not refill plan quotas.
- Official sources: [Source 1](https://developers.google.com/profile/help/benefits?hl=en), [Source 2](https://support.google.com/googleone/answer/14534406?hl=en), [Source 3](https://developers.google.com/profile/help/faq?hl=en), [Source 4](https://antigravity.google/docs/models/?app=antigravity), [Source 5](https://me.developers.google.com/benefits), [Source 6](https://antigravity.google/docs/gemini-api/)

<a id="openrouter"></a>

### OpenRouter free models

- Reported allowance: Selected models with a listed :free variant; limits and availability vary.
- Reported offer type: Ongoing free access
- Registration: Required; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: Not confirmed; consult provider signup and regional terms.
- Overage: Not confirmed; check billing settings before enabling paid usage.
- Notes: Only models with a free catalog entry qualify. Paid fallbacks can incur charges; use only free fallbacks or openrouter/free.
- Official sources: [Source 1](https://openrouter.ai/docs/guides/routing/model-variants/free)

<a id="glm-flash"></a>

### Zhipu GLM-4.7-Flash

- Reported allowance: Official announcement offers free API calls; account limits apply.
- Reported offer type: Ongoing free access
- Registration: Required; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: Not confirmed; consult provider signup and regional terms.
- Overage: Not confirmed; check billing settings before enabling paid usage.
- Notes: China-based BigModel platform. Text input/output; phone and identity requirements need confirmation. GLM-4.5-Flash has been superseded.
- Official sources: [Source 1](https://www.zhipuai.cn/zh/news/148), [Source 2](https://docs.bigmodel.cn/cn/guide/models/free/glm-4.7-flash)

<a id="bocha"></a>

### Bocha (博查)

- Reported allowance: The Web Search API free trial pack includes 1,000 calls for CNY 0 and is valid for three months.
- Reported offer type: One-time trial
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: Sign in to the Bocha Open Platform. The Trae Work guide directs users to redeem TraeWork in the Overview panel. The DeepSeek Harness guide also publishes a redemption code, dsh-web-search-bocha, for 1,000 Web Search calls.
- Overage: After the pack is exhausted, Web Search calls draw CNY 0.036 each from the prepaid account balance.
- Notes: The guides do not specify code deadlines, repeat redemptions or stacking. Count one published allowance. Separate discretionary grants mentioned in the terms have no confirmed current award size or application window.
- Official sources: [Source 1](https://docs.bocha.cn/pricing), [Source 2](https://docs.bocha.cn/integrations/trae-work), [Source 3](https://docs.bocha.cn/integrations/deepseek-harness), [Source 4](https://open.bochaai.com/terms-of-service)

<a id="searchx"></a>

### SearchX

- Reported allowance: 3,000 requests per day on Free, up to 60 per minute.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Not required.
- Last verified: 2026-12-21.
- Eligibility: Register for a SearchX API key. No card is required.
- Overage: Higher limits and premium features are available on paid plans.
- Notes: The hosted free plan includes keyword and hybrid search, extraction, site mapping and crawling. Semantic search and AI answers require higher tiers.
- Official sources: [Source 1](https://searchx.dev/pricing), [Source 2](https://searchx.dev/)

<a id="unsearch"></a>

### UnSearch

- Reported allowance: 5,000 hosted queries per month on the Free plan.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Not required.
- Last verified: 2026-12-21.
- Eligibility: Create an account and use an API key. No payment card is required for the hosted free tier.
- Overage: Higher hosted allowances are available on paid plans.
- Notes: The hosted allowance is distinct from deploying the software on your own infrastructure.
- Official sources: [Source 1](https://unsearch.dev/)

<a id="nimble"></a>

### Nimble

- Reported allowance: 5,000 free requests/month; the free tier advertises access to all APIs.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Not confirmed; consult provider signup and regional terms.
- Overage: Not confirmed; check billing settings before enabling paid usage.
- Notes: Search, Extract, Crawl and Map are available. Do not assume the monthly balance is independently repeated for every endpoint.
- Official sources: [Source 1](https://www.nimbleway.com/pricing)

<a id="you"></a>

### You.com free MCP

- Reported allowance: 100 search queries/day via the free MCP profile.
- Reported offer type: Recurring allowance
- Registration: Not required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Free MCP profile; no signup required.
- Overage: The free profile has a daily limit; paid authenticated API usage is separate.
- Notes: No account or API key. Use https://api.you.com/mcp?profile=free for you-search and you-discover. This is distinct from authenticated REST API trial credits.
- Official sources: [Source 1](https://you.com/pricing), [Source 2](https://you.com/docs/agents/mcp-server)

<a id="parallel"></a>

### Parallel Developer API

- Reported allowance: $5/month per eligible organization, covering up to 5,000 Search or Extract requests.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Required.
- Last verified: 2026-11-06.
- Eligibility: Eligible organization with a card on file; one monthly grant per organization.
- Overage: Usage above $5 is billed at standard rates. Configure spend limits and auto-reload deliberately.
- Notes: Shared across APIs, not 5,000 calls plus another $5. Unused monthly credit expires; one payment card activates one organization. Marketplace and postpaid organizations are excluded. Signup bonuses are separate.
- Official sources: [Source 1](https://parallel.ai/pricing), [Source 2](https://parallel.ai/blog/free-tier-parallel)

<a id="linkup"></a>

### Linkup

- Reported allowance: Eligible accounts topped back up to $20/month (about 4,000 raw standard/fast searches).
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: Sign up with a professional email; monthly refills apply to eligible accounts.
- Overage: API endpoints deduct from account credits; paid top-ups are separate. Verify spend limits.
- Notes: Working/professional email required for the automatic signup grant. This is a balance refill to $20, not a cumulative $20 monthly bonus. Search, Fetch and Research share funds; deep search and generated answers cost more.
- Official sources: [Source 1](https://docs.linkup.so/pages/documentation/platform/pricing), [Source 2](https://www.linkup.so/pricing)

<a id="brightdata"></a>
<a id="brightdata-mcp"></a>
<a id="brightdata-browser"></a>
<a id="brightdata-unlocker"></a>
<a id="brightdata-scraper"></a>
<a id="brightdata-agent-browser"></a>

### Bright Data shared account credits

- SERP API: 1 credit per request
- Web Unlocker: 1 credit per request
- Web Scraper API: 1 credit per record
- Scraper Studio: 1 credit per page load
- Browser API: 5 credits per MB
- MCP Server: Uses the same account balance
- Agent Browser: Cloud browser access on the Browser API route; its pricing page expresses the shared free tier as 1 GB per month.
- Reported allowance: 5,000 credits per account each month, shared across supported products and MCP. The balance resets on the first of the month.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Not required.
- Last verified: 2026-12-21.
- Eligibility: New Bright Data accounts receive the free tier without a payment card. Team members share the account balance.
- Overage: Without deposited funds, requests stop when credits run out. Funded accounts can incur usage charges.
- Notes: Unused credits do not roll over. Proxy products are excluded. Agent Browser uses the Scraping Browser infrastructure; its free-tier display is an alternative measure of this account balance.
- Official sources: [Source 1](https://brightdata.com/blog/comparison/bright-data-cli-vs-python-sdk), [Source 2](https://docs.brightdata.com/products/mcp-server/overview), [Source 3](https://brightdata.com/blog/web-data/best-free-web-scrapers), [Source 4](https://brightdata.com/ai/agent-browser)

<a id="searlo"></a>

### Searlo

- Reported allowance: 3,000 one-time signup credits. New grants are valid for one year.
- Reported offer type: One-time trial
- Registration: Required; credit card: Not required.
- Last verified: 2026-12-21.
- Eligibility: Create an account to receive the credits automatically, without a card.
- Overage: Buy prepaid credit packs for further use. Buying more extends the validity of active credits.
- Notes: A completed web search uses one credit even with no results; failed calls are free. Rendered pages can cost more. Credits already held before December 7, 2026 retain their original non-expiring terms.
- Official sources: [Source 1](https://searlo.tech/pricing)

<a id="brave"></a>

### Brave Search API

- Reported allowance: $5/month on the Search plan, equivalent to 1,000 searches at $5/1K.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Required.
- Last verified: 2026-11-06.
- Eligibility: Register with a credit card; a refundable $0/$1 verification hold may apply. Attribute Brave Search API in the project website/about page.
- Overage: To stay within the free grant, set prepaid amount to $0 and review usage limits. Additional funded usage is paid.
- Notes: A standalone free plan is no longer offered. Free monthly credits still exist; the provider asks for project attribution. Do not combine credits across separate plans into one Search allowance.
- Official sources: [Source 1](https://brave.com/search/api/), [Source 2](https://api-dashboard.search.brave.com/documentation/resources/help-feedback), [Source 3](https://brave.com/blog/most-powerful-search-api-for-ai/)

<a id="youtube"></a>

### YouTube Data API v3

- Reported allowance: Default project quota per day: 100 search.list calls, 100 videos.insert calls and 10,000 units combined for other endpoints.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: Enable YouTube Data API v3 in a Google Cloud project. Use an API key for public data or OAuth when user authorization is required.
- Overage: To increase the project's quota, request an extension through YouTube's compliance process.
- Notes: Search is limited to YouTube content. Each search results page uses a call in the search bucket; quotas reset at midnight Pacific Time.
- Official sources: [Source 1](https://developers.google.com/youtube/data/getting-started), [Source 2](https://developers.google.com/youtube/data/determine_quota_cost), [Source 3](https://developers.google.com/youtube/data/reference/rest/v3/search/list)

<a id="serpapi"></a>

### SerpApi

- Reported allowance: 250 searches/month; 50 searches/hour.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Create an account and API key; the official 2026 hackathon guide confirms no card is needed.
- Overage: The pricing FAQ offers manual or automatic early renewal; check account renewal settings.
- Notes: Successful searches count; cached, failed and errored searches do not. Result count does not change the search unit.
- Official sources: [Source 1](https://serpapi.com/pricing), [Source 2](https://serpapi.github.io/serpapi-pyconza-hackathon-2026/index.html)

<a id="serper"></a>

### Serper

- Reported allowance: 2,500 starter queries; no recurring reset is promised publicly.
- Reported offer type: One-time trial
- Registration: Required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Not confirmed; consult provider signup and regional terms.
- Overage: New queries stop when credits reach zero; only successful responses consume credits.
- Notes: Budget this as a one-time starter allowance. The public page does not explicitly state renewal or free-credit expiry; do not confuse paid-pack validity with trial expiry.
- Official sources: [Source 1](https://serper.dev/)

<a id="llmlayer"></a>

### LLMLayer

- Reported allowance: USD 1 in prepaid signup credit, enough for about 500 basic searches at the published rate.
- Reported offer type: One-time trial
- Registration: Required; credit card: Not required.
- Last verified: 2026-12-21.
- Eligibility: Register for an API key. The signup credit requires no card.
- Overage: Add prepaid credits to continue when the balance is exhausted.
- Notes: Search, answers, extraction and crawling draw from the same balance at different rates. Credits do not expire.
- Official sources: [Source 1](https://llmlayer.ai/pricing), [Source 2](https://docs.llmlayer.ai/introduction)

<a id="google-cse"></a>

### Google Custom Search JSON API

- Reported allowance: 100 queries/day for existing customers only, until shutdown on 2027-01-01.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Not required.
- Last verified: 2026-12-21.
- Eligibility: Existing Custom Search JSON API customers only; requires a configured engine and API key.
- Overage: Additional requests require enabling billing: $5/1K, up to 10K/day.
- Notes: Closed to new customers. This is a legacy Programmable Search API, not Gemini grounding.
- Official sources: [Source 1](https://developers.google.com/custom-search/v1/overview)

<a id="fal"></a>

### fal Startup Program

- Reported allowance: Approved startups start with USD 1,000 in fal credits. The published scale and growth tiers raise the total to USD 2,500 and USD 5,000 respectively.
- Reported offer type: Application / promotion
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: Apply with a fal account and a startup based in Europe or Asia with demonstrable traction or venture backing. Approval is required.
- Overage: Scaling the grant requires qualifying fal spend and a request: USD 1,000/month for Scale and USD 2,500/month for Growth.
- Notes: The published thresholds apply to spend on fal. The credits are startup funding, not a recurring allowance for every API user.
- Official sources: [Source 1](https://fal.ai/startup-program)

<a id="you-signup"></a>

### You.com API signup credits

- Reported allowance: USD 10 in Web Search API credit at signup, plus USD 90 after account verification, for up to USD 100 total.
- Reported offer type: One-time trial
- Registration: Required; credit card: Not required.
- Last verified: 2026-12-21.
- Eligibility: Create a developer account; complete verification for the additional credit. No payment card is required.
- Overage: Add a payment method to move to a paid plan or continue after the free credits run out.
- Notes: Free signup credits expire after 60 days. The free tier's daily query limit is a usage ceiling, not another USD 100 grant.
- Official sources: [Source 1](https://you.com/pricing/web-search-apis), [Source 2](https://about.you.com/pricing)

<a id="parallel-mcp"></a>

### Parallel Personal MCP

- Reported allowance: Free personal web search and fetch with variable limits; no fixed public quota.
- Reported offer type: Ongoing free access
- Registration: Not required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Personal use through the free hosted MCP server.
- Overage: Variable personal-use limits apply; paid API access is separate.
- Notes: Personal MCP access is distinct from Developer API billing and its card-backed monthly credit.
- Official sources: [Source 1](https://parallel.ai/pricing)

<a id="keenable"></a>

### Keenable Search API

- Reported allowance: 100,000 requests/month per organization; search and fetch each consume one credit.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Create an organization and API key; no card needed for the free allowance.
- Overage: Returns 402 without credits. Optional auto top-up can charge immediately when enabled below its threshold; leave it off for a free-only budget.
- Notes: Resets on the organization creation day (last day in shorter months). 10 RPS per organization. Paid usage after the allowance is $4/1K; not a guaranteed performance or uptime claim. Credit prices can be organization-specific; read the returned usage rather than assuming every operation always costs one credit.
- Official sources: [Source 1](https://keenable.ai/pricing), [Source 2](https://docs.keenable.ai/credits)

<a id="keenable-keyless"></a>

### Keenable keyless access

- Reported allowance: Shared pool of 1,000 requests/hour per IP per endpoint; 10 RPS.
- Reported offer type: Ongoing free access
- Registration: Not required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: No API key or account; capacity shared by callers on the same public IP.
- Overage: Hourly limits apply; 429 responses include retry guidance.
- Notes: Anonymous access is separate from the account monthly grant and from paid x402 calls. Shared hosting shares the IP pool. HTTP, MCP and CLI can be tried without an account.
- Official sources: [Source 1](https://docs.keenable.ai/), [Source 2](https://keenable.ai/pricing)

<a id="search1"></a>

### Search1API

- Reported allowance: 100 signup credits, no expiry; no monthly replenishment.
- Reported offer type: One-time trial
- Registration: Required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Check provider signup and regional terms.
- Overage: Returns 402 when balance cannot cover a request. Auto top-up is optional and off by default.
- Notes: Basic search, news or crawl costs one credit; agentic search five; deep crawl twenty. Additional page extraction changes the cost.
- Official sources: [Source 1](https://s1.dev/pricing), [Source 2](https://s1.dev/docs/essentials/credits-and-limits)

<a id="gemini-grounding"></a>

### Gemini Google Search grounding

- Reported allowance: Gemini 3+ paid tier: first 5,000 search requests/month shared across models; search fee only.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: Eligible Gemini paid-tier project and supported model; billing required.
- Overage: Above the search grant, search fees plus model token fees apply.
- Notes: This is not a zero-cost LLM pipeline: model tokens are billed. Search queries beyond the grant cost $14/1K. Free-tier availability varies by model; do not apply a legacy model allowance to every Gemini model. Default daily cap: 1,500 search queries/project; one prompt can trigger multiple billed queries.
- Official sources: [Source 1](https://ai.google.dev/gemini-api/docs/pricing), [Source 2](https://ai.google.dev/gemini-api/docs/google-search)

<a id="gemini-grounding-free"></a>

### Gemini Flash free-tier grounding

- Reported allowance: Google Search: 500 requests/day shared by eligible Flash and Flash-Lite models on the free tier.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Eligible free-tier project, supported Flash/Flash-Lite model and region. Not available for Pro on the free tier; verify current model availability.
- Overage: Free-tier limits apply; switching to a paid project changes model and grounding billing. Do not assume 500/day applies to every model.
- Notes: The official tool-pricing table lists a free-tier allowance for Flash/Flash-Lite; Gemini 3+ paid-tier grounding follows a different policy. Model inference has its own free-tier rate limits and data-use terms.
- Official sources: [Source 1](https://ai.google.dev/gemini-api/docs/pricing), [Source 2](https://ai.google.dev/gemini-api/docs/google-search)

<a id="ceramic"></a>

### Ceramic Search

- Reported allowance: 1,000 free queries at signup; no recurring reset promised.
- Reported offer type: One-time trial
- Registration: Required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Create an account and generate an API key. Regional or identity restrictions not confirmed.
- Overage: Further pay-as-you-go usage is priced at $0.25/1K queries. Exhaustion behavior and automatic payment settings are not confirmed.
- Notes: Official quickstart calls the signup grant 1,000 credits; pricing calls it 1,000 queries. Treat it as a one-time starter allowance. Free-credit expiry is not stated; Pro monthly resets do not establish a recurring free grant. Pay-as-you-go plan lists 20 QPS per organization.
- Official sources: [Source 1](https://www.ceramic.ai/pricing), [Source 2](https://docs.ceramic.ai/api/search/quickstart)

<a id="tinysearch"></a>

### TinyFish TinySearch

- Reported allowance: Free: 30 requests/minute and 500 requests/hour.
- Reported offer type: Ongoing free access
- Registration: Required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Free endpoint limits apply; Wallet-funded products are metered separately.
- Notes: TinySearch remains free at any Wallet balance. TinyAgent, TinyBrowser and monitoring are separate paid products.
- Official sources: [Source 1](https://www.tinyfish.ai/pricing)

<a id="tinyfetch"></a>

### TinyFish TinyFetch

- Reported allowance: Free: 150 URLs/minute and 1,000 URLs/day.
- Reported offer type: Ongoing free access
- Registration: Required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Free URL limits apply; other TinyFish products can consume paid Wallet funds.
- Notes: Renders JavaScript pages and returns Markdown, HTML or JSON. No funded Wallet is required for TinyFetch.
- Official sources: [Source 1](https://www.tinyfish.ai/pricing), [Source 2](https://www.tinyfish.ai/fetch)

<a id="browserbase"></a>

### Browserbase Free Plan

- Reported allowance: Free plan includes 1,000 Search calls, 1,000 Fetch calls and 1 browser hour.
- Reported offer type: Ongoing free access
- Registration: Required; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Free-plan exhaustion behavior and optional paid settings need confirmation.
- Notes: Browser time resets monthly. The reviewed pricing page does not explicitly establish Search/Fetch replenishment cadence. Three concurrent browsers and 15-minute sessions; Fetch does not execute JavaScript and has a 5 MB limit.
- Official sources: [Source 1](https://www.browserbase.com/pricing), [Source 2](https://www.browserbase.com/blog/free-plan), [Source 3](https://docs.browserbase.com/platform/fetch/overview)

<a id="browserbeam"></a>

### Browserbeam

- Reported allowance: 5,000 trial credits; no recurring refill or expiry established.
- Reported offer type: One-time trial
- Registration: Required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Check account billing settings before enabling paid usage.
- Notes: Runtime, proxy traffic, AI selectors and CAPTCHA operations consume credits at different rates. Not equivalent to 5,000 page fetches.
- Official sources: [Source 1](https://browserbeam.com/)

<a id="apify"></a>

### Apify

- Reported allowance: $5 in platform usage each month.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Check account billing settings before enabling paid usage.
- Notes: Actor fees, compute, storage and proxies can all consume the balance. An open-source Actor is not necessarily free to run on the hosted platform.
- Official sources: [Source 1](https://apify.com/pricing)

<a id="scrapingbee"></a>

### ScrapingBee

- Reported allowance: 1,000 free API credits to try the service.
- Reported offer type: One-time trial
- Registration: Required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Check account billing settings before enabling paid usage.
- Notes: Rendering, premium proxies, extraction and dedicated APIs can have different credit multipliers. No recurring trial reset is promised.
- Official sources: [Source 1](https://www.scrapingbee.com/pricing/)

<a id="scraperapi"></a>

### ScraperAPI

- Reported allowance: 5,000 API credits during a 7-day trial.
- Reported offer type: One-time trial
- Registration: Required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Check account billing settings before enabling paid usage.
- Notes: Credits are not a universal count of successful URLs; request features can change cost. No recurring free API balance established on this page.
- Official sources: [Source 1](https://www.scraperapi.com/pricing/)

<a id="browserless"></a>

### Browserless

- Reported allowance: 1,000 units/month; two concurrent browsers, two-minute maximum sessions.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Check account billing settings before enabling paid usage.
- Notes: Units meter runtime and optional services; proxy use consumes extra units. Not 1,000 guaranteed pages.
- Official sources: [Source 1](https://www.browserless.io/pricing)

<a id="browser-use"></a>

### Browser Use Cloud

- Reported allowance: $1 signup credit per person; never expires.
- Reported offer type: One-time trial
- Registration: Required; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Check account billing settings before enabling paid usage.
- Notes: Cloud browsers, model inference and network traffic are metered. The MIT local harness is a separate self-hosted option, not unlimited hosted API access.
- Official sources: [Source 1](https://browser-use.com/pricing)

<a id="hyperbrowser"></a>

### Hyperbrowser

- Reported allowance: 5,000 starter credits with a free account.
- Reported offer type: One-time trial
- Registration: Required; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Check account billing settings before enabling paid usage.
- Notes: Vendor equates this to 50 browser hours or 5,000 fetched pages at base rates; one shared balance, not both. No monthly refill stated.
- Official sources: [Source 1](https://www.hyperbrowser.ai/pricing)

<a id="kernel"></a>

### Kernel

- Reported allowance: $5 in browser usage credits/month; five concurrent browsers.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Check account billing settings before enabling paid usage.
- Notes: The free plan is $0/month plus usage costs beyond included credit. Paid hobbyist allowances are not free-plan grants.
- Official sources: [Source 1](https://www.kernel.sh/pricing)

<a id="zyte"></a>

### Zyte API

- Reported allowance: $5 credit for a 30-day trial.
- Reported offer type: One-time trial
- Registration: Required; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Check account billing settings before enabling paid usage.
- Notes: Success-based prices depend on the target and whether browser rendering is needed; no fixed request total.
- Official sources: [Source 1](https://www.zyte.com/pricing/)

<a id="oxylabs"></a>

### Oxylabs Web API

- Reported allowance: $5 welcome credit toward products.
- Reported offer type: One-time trial
- Registration: Required; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Check account billing settings before enabling paid usage.
- Notes: Search, Scrape, proxies and Agent Browser share a product portfolio. Confirm welcome-credit expiry and product eligibility; not a monthly grant.
- Official sources: [Source 1](https://oxylabs.io/pricing)

<a id="browse-ai"></a>

### Browse AI

- Reported allowance: 50 credits/month; up to 50 pages or 500 rows.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Check account billing settings before enabling paid usage.
- Notes: REST endpoints and integrations are included. Page/row accounting can reduce the number of tasks; two websites and three users on Free.
- Official sources: [Source 1](https://www.browse.ai/website-to-api), [Source 2](https://help.browse.ai/en/articles/11429429-how-do-plans-and-pricing-work)

<a id="lightpanda"></a>

### Lightpanda Cloud

- Reported allowance: 10 browser hours/month; five concurrent sessions.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Check account billing settings before enabling paid usage.
- Notes: Explorer cloud plan; bring your own proxy. The open-source browser is a separate deployment route.
- Official sources: [Source 1](https://lightpanda.io/pricing)

<a id="cloudflare-browser-run"></a>

### Cloudflare Browser Run

- Reported allowance: Workers Free: 10 browser minutes/day and three concurrent browsers.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Free plan limits apply; paid Workers browser overages have separate rates.
- Notes: Browser hours are shared by Quick Actions and browser sessions. Paid Workers includes a different allowance; model-driven extraction may involve other charges. This is distinct from Cloudflare Web Search API.
- Official sources: [Source 1](https://developers.cloudflare.com/browser-run/pricing/)

<a id="doubao-search"></a>

### Doubao Search (豆包搜索)

- Reported allowance: 500 calls per Volcengine account per month, shared across supported Doubao Search types. Resets on the first of the month.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: Available to registered individual and enterprise Volcengine accounts using the networked-search service.
- Overage: The monthly grant is used first; subsequent usage depends on the billing mode activated on the account.
- Notes: The global and custom search interfaces share this allowance. Do not add a separate quota for each search type or confuse it with a model-token balance.
- Official sources: [Source 1](https://docs.volcengine.com/docs/networked-search/networked-search?lang=zh), [Source 2](https://docs.volcengine.com/docs/networked-search/doubao-search-global-edition?lang=zh)

<a id="andi"></a>

### Andi Search API

- Reported allowance: $5 developer starter credit; one API key and 10 requests/second.
- Reported offer type: One-time trial
- Registration: Required; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Check account billing settings before enabling paid usage.
- Notes: The consumer search site is free separately. API credits are prepaid; auto top-up is available. No recurring developer starter grant established.
- Official sources: [Source 1](https://andiai.com/), [Source 2](https://docs.andiai.com/)

<a id="algolia"></a>

### Algolia Free Plan

- Reported allowance: 10,000 search requests/month; 50,000 records and 5,000 crawls/month.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Check account billing settings before enabling paid usage.
- Notes: Application/site search over your indexed data, not an unrestricted public-web search engine. Grow plans have separate included usage and overage billing.
- Official sources: [Source 1](https://www.algolia.com/pricing)

<a id="meilisearch"></a>

### Meilisearch Cloud

- Reported allowance: 14-day cloud trial; no card required.
- Reported offer type: One-time trial
- Registration: Required; credit card: Not required.
- Last verified: 2026-11-06.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Check account billing settings before enabling paid usage.
- Notes: Managed indexing/search over your own data. Self-hosted software and hosted cloud billing are separate.
- Official sources: [Source 1](https://www.meilisearch.com/pricing)

<a id="voyage-ai"></a>

### Voyage AI retrieval models

- Reported allowance: Initial model-specific allowances per account. The listed Voyage 4 text embedding models have a 200 million token threshold; voyage-finance-2 and voyage-law-2 have a 50 million token threshold.
- Reported offer type: One-time trial
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: Use a Voyage account and API key. Consult the model's pricing row for its applicable threshold.
- Overage: Beyond the initial threshold, usage is priced by model and input unit.
- Notes: There is no monthly reset stated. Multimodal rows distinguish text tokens from pixels; these limits are not a single transferable balance.
- Official sources: [Source 1](https://docs.voyageai.com/docs/pricing)

<a id="builtwith"></a>

### BuiltWith Free API

- Reported allowance: Free technology-group summary lookups, limited to one request/second.
- Reported offer type: Ongoing free access
- Registration: Required; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Check account billing settings before enabling paid usage.
- Notes: Returns group/category counts and update dates, not the full paid technology profile or lead-list API. Requires an API key; no universal unlimited-use claim.
- Official sources: [Source 1](https://api.builtwith.com/free-api)

<a id="kimi-trial"></a>

### Kimi API first top-up voucher

- Reported allowance: CNY 15 after first top-up, valid for three months from issue.
- Reported offer type: Application / promotion
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: China platform only. Complete individual or enterprise verification and make a first top-up before claiming the voucher.
- Overage: Eligible usage draws on the voucher first, then the cash balance. Insufficient balance returns HTTP 429.
- Notes: Registration alone does not qualify. Check the console for eligible models. Search fees may be separate.
- Official sources: [Source 1](https://www.kimi.com/en/help/kimi-api/api-free-trial)

<a id="consensus"></a>

### Consensus API

- Reported allowance: 30 API/MCP calls/month on Free; shared allowance, resets on the first.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Free plan is capped at 30 calls with no additional paid usage; paid plans have different caps.
- Notes: Academic paper search. API and MCP share the same plan balance; request complexity and paper count can affect consumption.
- Official sources: [Source 1](https://docs.consensus.app/api-get-started), [Source 2](https://help.consensus.app/en/articles/17680317-how-to-connect-consensus-to-other-ai-tools)

<a id="ahrefs-test"></a>

### Ahrefs API test queries

- Reported allowance: Eligible test queries consume zero API units. Site Explorer examples are restricted to ahrefs.com, yep.com, firehose.com and URLs on those domains.
- Reported offer type: Ongoing free access
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: The test-query guide explicitly confirms access for users on paid plans with an API key. Free-account eligibility is not established by that guide.
- Overage: Queries outside the documented sample parameters are subject to normal plan access and API-unit consumption.
- Notes: For Keywords Explorer and SERP Overview, use only the documented test keywords and parameter limits. This entitlement does not provide arbitrary free searches. Free test responses are capped at 100 results.
- Official sources: [Source 1](https://docs.ahrefs.com/en/api/docs/free-test-queries), [Source 2](https://docs.ahrefs.com/en/api/docs/introduction)

<a id="felo-api"></a>

### Felo v2 search-grounded chat and web extraction

- Reported allowance: Limited-time free access to v2 search-grounded chat and web extraction for eligible accounts. No fixed quota or end date is published in the billing guide.
- Reported offer type: Application / promotion
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: Requires Felo API access and an account entitled to the relevant v2 operation; endpoint rate limits still apply.
- Overage: Check the account's entitlement before using paid operations. New /api/v1/data endpoints use separate platform billing.
- Notes: Scope is /v2/chat and /v2/web/extract. The limited-time offer does not extend to the newer standalone web search endpoint or establish recurring free credits for the Model API.
- Official sources: [Source 1](https://openapi.felo.ai/docs/faq/billing-and-credits), [Source 2](https://openapi.felo.ai/docs/api-reference/chat), [Source 3](https://openapi.felo.ai/docs/api-reference/web-fetch), [Source 4](https://openapi.felo.ai/pricing)

<a id="google-ai-ultra-5x"></a>

### Google AI Ultra 5x developer credits

- Cataloged clients: Antigravity CLI
- Reported allowance: Paid Ultra 5x subscription required. USD 40 in Google Cloud credits each month, valid for one year per grant.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: Link an active Google AI Ultra 5x subscription to your Google Developer Profile. Family sharing excludes this benefit. Claim it in My Benefits and apply it to one Cloud Billing account. Automatic application requires a valid payment method.
- Overage: Gemini API Prepay requires a positive prepaid balance. Eligible credits are used first. Further usage can consume prepaid funds or incur postpaid charges.
- Notes: Monthly grants follow the first activation date. In Antigravity, a Gemini API key can fund local Gemini chats on desktop v2.38.0+ or CLI sessions using the Gemini provider. It does not refill plan quotas.
- Official sources: [Source 1](https://developers.google.com/profile/help/benefits?hl=en), [Source 2](https://support.google.com/googleone/answer/14534406?hl=en), [Source 3](https://developers.google.com/profile/help/faq?hl=en), [Source 4](https://antigravity.google/docs/models/?app=antigravity), [Source 5](https://me.developers.google.com/benefits), [Source 6](https://antigravity.google/docs/gemini-api/)

<a id="google-ai-ultra-20x"></a>

### Google AI Ultra 20x developer credits

- Cataloged clients: Antigravity CLI
- Reported allowance: Paid Ultra 20x subscription required. USD 100 in Google Cloud credits each month, valid for one year per grant.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: Link an active Google AI Ultra 20x subscription to your Google Developer Profile. Family sharing excludes this benefit. Claim it in My Benefits and apply it to one Cloud Billing account. Automatic application requires a valid payment method.
- Overage: Gemini API Prepay requires a positive prepaid balance. Eligible credits are used first. Further usage can consume prepaid funds or incur postpaid charges.
- Notes: Monthly grants follow the first activation date. In Antigravity, a Gemini API key can fund local Gemini chats on desktop v2.38.0+ or CLI sessions using the Gemini provider. It does not refill plan quotas.
- Official sources: [Source 1](https://developers.google.com/profile/help/benefits?hl=en), [Source 2](https://support.google.com/googleone/answer/14534406?hl=en), [Source 3](https://developers.google.com/profile/help/faq?hl=en), [Source 4](https://antigravity.google/docs/models/?app=antigravity), [Source 5](https://me.developers.google.com/benefits), [Source 6](https://antigravity.google/docs/gemini-api/)

<a id="google-ai-ultra-agent-pilot"></a>

### Google AI Ultra third-party coding agent pilot

- Cataloged clients: Amp, fx, Hermes Agent, omp, OpenClaw, OpenCode, Pi
- Reported allowance: One monthly Gemini quota shared across seven coding tools and their supported models through January 9, 2027. Independent of Antigravity, Gemini app and AI Studio limits.
- Reported offer type: One-time trial
- Registration: Required; credit card: Not required.
- Last verified: 2026-12-21.
- Eligibility: In a supported client, select Google AI Ultra plan and sign in with the personal Gmail account of the individual Ultra subscriber or paying family manager. Shared family members, Pro, Plus and Workspace accounts are ineligible.
- Overage: At the monthly cap, switch to a Gemini API key to continue under API billing. Eligible [Ultra 5x](#google-ai-ultra-5x) or [Ultra 20x](#google-ai-ultra-20x) developer credits can cover eligible API usage.
- Notes: No API key is needed for plan sign-in. Requests follow Gemini API Unpaid Services terms. Prompts, code context, tool calls and responses may be used to improve Google products. Google advises against sending confidential enterprise code through this connection.
- Official sources: [Source 1](https://aistudio.google.com/docs/google-ai-plan-in-other-apps), [Source 2](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/)

<a id="openai-codex-for-oss"></a>

### OpenAI Codex for Open Source

- Cataloged clients: Codex
- Reported allowance: OpenAI reviews API credit grants per project, up to $25,000 per approved project. Selected maintainers receive six months of ChatGPT Pro with Codex.
- Reported offer type: Application / promotion
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: Maintainers of active open-source projects can apply. OpenAI reviews applications on a rolling basis and considers project adoption, ecosystem importance and evidence of ongoing maintenance.
- Overage: The fund sets each project grant individually. Check the award terms for its expiry and the receiving API organization for billing after the grant is exhausted.
- Notes: Project credits support work such as pull request review, release automation and issue triage. The Pro benefit covers day-to-day maintainer use of Codex. Access to Codex Security is reviewed separately. The Codex client tag refers to the included Pro subscription. Project API grants are approved separately.
- Official sources: [Source 1](https://openai.com/form/codex-for-oss/), [Source 2](https://openai.com/form/codex-open-source-fund/)

<a id="chatgpt-pro-api"></a>

### ChatGPT Pro API credits

- Reported allowance: Paid Pro 100, 200 or 500 includes USD 100, 200 or 500 respectively per full monthly billing period.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Not required.
- Last verified: 2026-12-21.
- Eligibility: Linking disables Codex access through all API keys in the selected organization, including use funded by purchased credits. Remove the benefit to restore that access. Subscription sign-in to Codex and ordinary API calls remain available. Subscription owner. Plus and free trials excluded. Eligible paid plan for at least seven days. Use the same email and own the receiving API organization with billing access. Availability varies.
- Overage: Promotional credits apply first. Purchased credits or auto-recharge may then cover usage. Requests stop without funds.
- Notes: Claim in Billing under API credits. One linked organization. First grant prorated, renewals automatic while eligible, no rollover. No additional API payment method required. Excludes Codex, including API-key use.
- Official sources: [Source 1](https://help.openai.com/en/articles/20001626-api-credits-benefit-for-eligible-chatgpt-subscriptions), [Source 2](https://developers.openai.com/api/docs/guides/chatgpt-api-credits), [Source 3](https://chatgpt.com/settings/billing)

<a id="chatgpt-business-api"></a>

### ChatGPT Business API credits

- Reported allowance: Paid Standard and Premium seats contribute USD 20 and 100 respectively per month, pooled up to USD 500.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Not required.
- Last verified: 2026-12-21.
- Eligibility: Workspace owner. Annual prepaid workspaces receive an annual grant capped at USD 6,000. Eligible paid plan for at least seven days. Use the same email and own the receiving API organization with billing access. Availability varies.
- Overage: Promotional credits apply first. Purchased credits or auto-recharge may then cover usage. Requests stop without funds.
- Notes: Claim in Billing under API credits. One linked organization. First grant prorated, renewals automatic while eligible, no rollover. No additional API payment method required. Excludes Codex, including API-key use.
- Official sources: [Source 1](https://help.openai.com/en/articles/20001626-api-credits-benefit-for-eligible-chatgpt-subscriptions), [Source 2](https://developers.openai.com/api/docs/guides/chatgpt-api-credits), [Source 3](https://chatgpt.com/settings/billing)

<a id="claude-individual-api"></a>

### Claude Max and Ultra API credits

- Reported allowance: Paid Max includes USD 100 and Ultra includes USD 200 per month.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Not required.
- Last verified: 2026-12-21.
- Eligibility: Subscription holder. Pro excluded. Seven days on an eligible plan. Console Owner, Admin or Billing role required. No additional API card needed.
- Overage: Monthly grant first, then purchased credits or auto-reload if configured. Requests stop without funds.
- Notes: Link one Console organization in Billing. No rollover. Supports the Claude API and API-key runs of claude -p. Does not extend signed-in Claude Code limits.
- Official sources: [Source 1](https://support.claude.com/en/articles/17154008-monthly-api-credits-for-max-ultra-and-team-plans)

<a id="claude-team-api"></a>

### Claude Team API credits

- Reported allowance: Paid Team seats contribute USD 20 per Standard or USD 100 per Premium seat monthly, pooled up to USD 500.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Not required.
- Last verified: 2026-12-21.
- Eligibility: Team Owner or Primary Owner. Seven days on an eligible plan. Console Owner, Admin or Billing role required. No additional API card needed.
- Overage: Monthly grant first, then purchased credits or auto-reload if configured. Requests stop without funds.
- Notes: Link one Console organization in Billing. No rollover. Supports the Claude API and API-key runs of claude -p. Does not extend signed-in Claude Code limits.
- Official sources: [Source 1](https://support.claude.com/en/articles/17154008-monthly-api-credits-for-max-ultra-and-team-plans)

<a id="google-cloud-welcome"></a>

### Google Cloud welcome credit

- Reported allowance: USD 300 for 90 days, once per eligible new customer.
- Reported offer type: One-time trial
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: New Google Cloud customers subject to verification and trial terms.
- Overage: Trial accounts close when exhausted or expired. Upgrading allows paid usage beyond coverage and retains eligible credits only until the original expiry.
- Notes: Excludes Gemini API, Antigravity and managed partner models. Gemini platform services are excluded for trial signup or upgrade on or after November 16, 2026.
- Official sources: [Source 1](https://docs.cloud.google.com/free/docs/free-cloud-features), [Source 2](https://aistudio.google.com/docs/billing)

<a id="lovable-workspace-grants"></a>

### Lovable workspace grants

- Reported allowance: 20 Cloud credits, 4 AI credits and 1 connector credit per workspace each month.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: Free, Pro and Business workspaces. Enterprise terms vary.
- Overage: Dedicated grants apply first. General credits and configured top-ups may then be consumed.
- Notes: Separate monthly pools for Lovable-hosted usage. No rollover or transfer to third-party API accounts.
- Official sources: [Source 1](https://docs.lovable.dev/introduction/subscription-plans), [Source 2](https://docs.lovable.dev/introduction/credits-and-usage)

<a id="lovable-referral"></a>

### Lovable referral rewards

- Reported allowance: An inviter can earn up to 400 general workspace credits per qualifying referral. A new invitee receives 10 build-and-chat credits at signup.
- Reported offer type: Application / promotion
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: The new user must sign up through the workspace invite link. Their first paid plan must include at least 100 monthly credits and their first month must be paid. Later upgrades cannot qualify an initially ineligible referral.
- Overage: After the referral award is used or expires, ordinary workspace plan limits and billing apply.
- Notes: Monthly payments earn the inviter 100 credits on the first qualifying payment and 25 on each later qualifying payment up to the cap. Annual payment grants the remaining entitlement immediately. Each reward expires 12 months after issue. The invitee bonus covers building and chatting only.
- Official sources: [Source 1](https://docs.lovable.dev/introduction/referral-program)

<a id="grok-bot-build"></a>

### Grok Bot with legacy Cursor / Grok Build

- Reported allowance: Weekly Grok Bot usage with paid Grok Build Pro, Pro+, Ultra or eligible Teams seats. Amount varies by plan.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: Sign in to Grok Bot with the same Grok Build account. No X subscription required for eligible Build accounts.
- Overage: Enabled on-demand billing can charge for additional usage up to the configured limit.
- Notes: Product usage only. Linking a separate SuperGrok or X Premium+ account does not stack allowances and cannot be undone.
- Official sources: [Source 1](https://grok.com/help/grok-bot/plans), [Source 2](https://docs.grok.com/build/agents-window/account/pricing/legacy-cursor-plans)

<a id="grok-bot-referral"></a>

### Grok Bot referral credits

- Reported allowance: USD 25 in extra product usage per qualifying referral, up to 20 referrals per calendar month. Credits expire after one year.
- Reported offer type: Application / promotion
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: Eligible US X Subscription Plus or higher, at least 24 hours after first payment. Legacy Grok Build and SuperGrok plans excluded. US invitee with a US card required.
- Overage: No additional referral award past the cap. Regular product usage terms apply.
- Notes: Qualifying new users must connect an established Gmail or Outlook account in Grok Bot or remain eligible seven days after the first payment. No external API grant established.
- Official sources: [Source 1](https://docs.grok.com/x-subscription/referral-program), [Source 2](https://grok.com/dashboard/referrals)

<a id="meta-muse-free"></a>

### Meta Muse free weekly usage

- Reported allowance: Weekly free usage in Muse. No fixed public token count confirmed.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: Limited availability by location and account.
- Overage: Wait for the weekly refresh, subscribe or purchase additional tokens.
- Notes: Personal agent usage. No independent API credit confirmed.
- Official sources: [Source 1](https://www.meta.com/en-gb/help/subscriptions/1021145227643680/), [Source 2](https://www.meta.com/help/subscriptions/28153473374286914/)

<a id="meta-muse-paid"></a>

### Meta Muse Power and Max

- Reported allowance: Paid Power includes 500 million Muse tokens per week and 10 phone calls per day. Paid Max includes 3 billion per week and 20 calls per day.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: Eligible adult Meta accounts in supported locations. Power costs USD 20 per month and Max USD 100 per month.
- Overage: Weekly plan usage does not carry over. Separately purchased additional tokens do not expire.
- Notes: Muse usage only. No transferable API allowance established.
- Official sources: [Source 1](https://www.meta.com/en-gb/help/subscriptions/1021145227643680/), [Source 2](https://www.meta.com/help/subscriptions/28153473374286914/)

<a id="manus-signup"></a>

### Manus signup credits

- Reported allowance: 1,000 credits on registration.
- Reported offer type: One-time trial
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: New free users.
- Overage: The signup grant does not refresh. Other credit pools have separate conditions.
- Notes: Expiry and API eligibility for this grant are unconfirmed.
- Official sources: [Source 1](https://help.manus.im/en/articles/11813668-are-there-any-discounts-or-special-offers), [Source 2](https://help.manus.im/en/articles/11711097-what-are-the-rules-for-credits-consumption-and-how-can-i-obtain-them)

<a id="manus-daily"></a>

### Manus daily credits

- Reported allowance: 300 daily refresh credits. Free accounts can spend at most 1,500 daily refresh credits per month.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: Manus 2.0 Lite only.
- Overage: The monthly consumption cap for daily credits does not apply to paid users.
- Notes: Separate from signup credits. No independent API grant confirmed.
- Official sources: [Source 1](https://help.manus.im/en/articles/11813668-are-there-any-discounts-or-special-offers), [Source 2](https://help.manus.im/en/articles/11711097-what-are-the-rules-for-credits-consumption-and-how-can-i-obtain-them)

<a id="chatgpt-adobe-promo"></a>

### ChatGPT Adobe plugin promotion

- Cataloged clients: ChatGPT, Codex
- Reported allowance: One-time award of 250 ChatGPT credits (USD 10 value), valid for 30 days after grant.
- Reported offer type: Application / promotion
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: Eligible US personal Plus or Pro accounts while the offer is displayed and supplies last.
- Overage: No recurring award. Standard ChatGPT usage limits apply after depletion.
- Notes: Accept before installing or connecting Adobe. Complete a successful Adobe task in ChatGPT or Codex on the same account within seven days. These are not API credits.
- Official sources: [Source 1](https://help.openai.com/en/articles/20001729-chatgpt-plus-and-pro-plugin-credit-promotions)

<a id="outcrawl"></a>

### Outcrawl

- Reported allowance: 1,000 shared credits/month.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Not required.
- Last verified: 2026-11-09.
- Eligibility: Account and API key required; regional restrictions were not stated in the reviewed public material.
- Overage: Not established in the reviewed public material; confirm billing controls before paid usage.
- Notes: Cloud browser sessions and Scout use the Outcrawl balance. Credit costs by operation, free-tier concurrency and region availability were not established in the reviewed source.
- Official sources: [Source 1](https://github.com/outcrawlai/scout)

## Pending review

Earlier research claims are preserved here for follow-up, not presented as current recommendations. Some offers may have changed or ended. Provider names and URLs also require confirmation where noted.

<a id="baidu-search"></a>

### Baidu AI Search

**Pending review — not a confirmed current free offer.**

- Reported allowance: The v2 web_search reference and its linked product billing table specify 1,500 calls per month, distributed daily at about 50 per day. The general v2 pricing table still lists 100 per day.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Unknown.
- Last verified: Not verified.
- Eligibility: Requires an eligible real-name authenticated Baidu Cloud account and API credentials.
- Overage: Free quota is used first. When it runs out, calls can be billed if postpaid usage is enabled; otherwise the guide says the request fails for insufficient quota.
- Notes: Review attempted 2026-12-21. The endpoint-specific rate is the stronger planning reference. No effective-date notice or account eligibility distinction reconciles both published rates. Check the AI Search resource quota for the relevant account in the Qianfan console before budgeting.
- Official sources: [Source 1](https://cloud.baidu.com/doc/qianfan-api/s/Jmwbl4qxs), [Source 2](https://cloud.baidu.com/doc/qianfan/s/1mh4sv6c4), [Source 3](https://cloud.baidu.com/doc/qianfan-docs/s/Jm8r1826a), [Source 4](https://cloud.baidu.com/doc/qianfan/s/nmweljpt3), [Source 5](https://console.bce.baidu.com/qianfan/studio/resource)

<a id="webpeel"></a>

### WebPeel

**Pending review — not a confirmed current free offer.**

- Reported allowance: The latest published npm package reviewed (0.22.0) advertises 500 hosted requests per week. Availability for new accounts is unconfirmed.
- Reported offer type: Recurring allowance
- Registration: Required; credit card: Unknown.
- Last verified: Not verified.
- Eligibility: The npm release describes an account with a free API key and no card. The older Python SDK describes anonymous access with a different limit.
- Overage: No current provider-hosted terms for usage above the allowance could be confirmed.
- Notes: Review attempted 2026-12-21. The hosted pricing and signup pages both returned HTTP 402 with DEPLOYMENT_DISABLED. No current signup entitlement or permanent closure was confirmed. The older SDK figure of 125 fetches/week is historical. Local self-hosting has separate infrastructure costs.
- Official sources: [Source 1](https://www.npmjs.com/package/webpeel/v/0.22.0), [Source 2](https://pypi.org/project/webpeel/), [Source 3](https://webpeel.dev/pricing), [Source 4](https://app.webpeel.dev/signup)

## No confirmed free offer

Reviewed services without an established standing free offer. Account-specific promotions may differ. These are excluded from the free catalog.

<a id="perplexity"></a>

### Perplexity Search API

**No confirmed free offer — excluded from the free catalog.**

- Reported allowance: No standard recurring free allowance confirmed in the pricing reviewed.
- Reported offer type: No free offer reported
- Registration: Required; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: Not confirmed; consult provider signup and regional terms.
- Overage: Paid per successful request; successful empty results are billed.
- Notes: Standard Search API: $5/1K successful requests; Fast Search: $1/1K. Up to five queries in one request count as one billed request. Distinct from Sonar and Agent APIs; no token fee on standalone Search.
- Official sources: [Source 1](https://docs.perplexity.ai/docs/getting-started/pricing)

<a id="unifuncs"></a>

### UniFuncs

**No confirmed free offer — excluded from the free catalog.**

- Reported allowance: No confirmed standing free hosted Web Search or Web Reader API allowance.
- Reported offer type: No free offer reported
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: Use the UniFuncs developer API under its API pricing schedule.
- Overage: The published Tier 1 base price for both endpoints is CNY 0.06 per call.
- Notes: 300 requests per minute is a rate limit. Pricing and Reader documentation describe cached reads differently; neither establishes a general free grant for fresh reads.
- Official sources: [Source 1](https://www.unifuncs.com/pricing), [Source 2](https://www.unifuncs.com/api/web-reader)

<a id="claude-search"></a>

### Claude Web Search

**No confirmed free offer — excluded from the free catalog.**

- Reported allowance: No standard recurring free search allowance confirmed.
- Reported offer type: No free offer reported
- Registration: Required; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: Check provider signup and regional terms.
- Overage: Tool invocations and model tokens are billed.
- Notes: Official API price is $10/1K searches plus token usage; failed searches are not billed. Free chat access is not a free developer API.
- Official sources: [Source 1](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool)

<a id="openai-search"></a>

### OpenAI Web Search

**No confirmed free offer — excluded from the free catalog.**

- Reported allowance: No standard recurring free search allowance confirmed.
- Reported offer type: No free offer reported
- Registration: Required; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: Check provider signup and regional terms.
- Overage: Tool calls and applicable tokens are billed.
- Notes: Standard web_search: $10/1K calls plus search-content tokens at model rates. Preview variants differ; free search-content tokens on some previews do not make the tool call free.
- Official sources: [Source 1](https://developers.openai.com/api/docs/pricing)

<a id="xai-search"></a>

### xAI Web Search

**No confirmed free offer — excluded from the free catalog.**

- Reported allowance: No standard recurring free search allowance confirmed.
- Reported offer type: No free offer reported
- Registration: Required; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: Check provider signup and regional terms.
- Overage: Tool invocations and model tokens are billed.
- Notes: Official pricing lists $5/1K web_search invocations plus model token costs. X Search has separate pricing.
- Official sources: [Source 1](https://docs.x.ai/developers/pricing)

<a id="glm-search"></a>

### GLM Web Search

**No confirmed free offer — excluded from the free catalog.**

- Reported allowance: No regular free search quota shown in the reviewed official price table.
- Reported offer type: No free offer reported
- Registration: Required; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: Check provider signup and regional terms.
- Overage: Search calls billed separately from any applicable model usage.
- Notes: Search-Std CNY 0.01/call; Search-Pro CNY 0.03; Sogou and Quark CNY 0.05. Free GLM model inference does not make search tools free.
- Official sources: [Source 1](https://docs.bigmodel.cn/cn/guide/start/pricing), [Source 2](https://docs.bigmodel.cn/cn/guide/tools/web-search)

<a id="mistral-search"></a>

### Mistral Websearch

**No confirmed free offer — excluded from the free catalog.**

- Reported allowance: No standing free allowance confirmed for the Web Search tool in the hosted Agents API.
- Reported offer type: No free offer reported
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: Hosted API use requires pay-as-you-go activation or a plan that includes API usage. Free client access does not establish an API entitlement.
- Overage: Mistral lists USD 30 per 1,000 Web Search calls. Check model charges separately.
- Notes: This finding applies to the hosted Web Search tool, not to every Mistral product.
- Official sources: [Source 1](https://docs.mistral.ai/models/web-search), [Source 2](https://docs.mistral.ai/admin/billing-usage/usage-limits), [Source 3](https://docs.mistral.ai/studio/agents/agent-tools/websearch)

<a id="openrouter-search"></a>

### OpenRouter Web Search

**No confirmed free offer — excluded from the free catalog.**

- Reported allowance: No standard free search allowance confirmed.
- Reported offer type: No free offer reported
- Registration: Required; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: OpenRouter API account; provider and engine conditions apply.
- Overage: Search adds charges even when paired with a free model.
- Notes: The :online/web plugin explicitly incurs extra cost even on :free models. Free model inference and free web search are distinct offers.
- Official sources: [Source 1](https://openrouter.ai/docs/guides/features/plugins/web-search)

<a id="deepseek-search"></a>

### DeepSeek Search and Fetch

**No confirmed free offer — excluded from the free catalog.**

- Reported allowance: No standing free Search/Fetch allowance established.
- Reported offer type: No free offer reported
- Registration: Required; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Check account billing settings before enabling paid usage.
- Notes: Both endpoints cost $0.75/1,000 successful requests. Empty results, failures and timeouts are not billed; using tools from an agent still incurs endpoint charges.
- Official sources: [Source 1](https://api-docs.deepseek.com/guides/search/)

<a id="tencent-search"></a>

### Tencent Yuanbao Search / WSA

**No confirmed free offer — excluded from the free catalog.**

- Reported allowance: No standing free quota established in the current billing page.
- Reported offer type: No free offer reported
- Registration: Required; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Check account billing settings before enabling paid usage.
- Notes: Current page uses Yuanbao Search branding. Prepaid packages and postpaid usage are listed; TokenHub plugin trials are a different service.
- Official sources: [Source 1](https://cloud.tencent.com/document/product/1806/121798)

<a id="kimi-search"></a>

### Kimi Web Search

**No confirmed free offer — excluded from the free catalog.**

- Reported allowance: No recurring free search-tool quota established.
- Reported offer type: No free offer reported
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Check account billing settings before enabling paid usage.
- Notes: Successful web search calls are billed separately. Failed or empty responses are not charged. Do not assume the [first top-up voucher](#kimi-trial) covers search fees.
- Official sources: [Source 1](https://www.kimi.com/en/help/kimi-api/api-pricing), [Source 2](https://www.kimi.com/en/help/kimi-api/api-free-trial)

<a id="liner"></a>

### Liner Search API

**No confirmed free offer — excluded from the free catalog.**

- Reported allowance: No confirmed standing free grant for Liner Web Search API calls.
- Reported offer type: No free offer reported
- Registration: Required; credit card: Unknown.
- Last verified: 2026-12-21.
- Eligibility: Create a Liner developer account and API key for the metered search service.
- Overage: Published Web Search pricing is USD 1 per 1,000 requests. Search uses the developer account's prepaid balance.
- Notes: Balance and usage lookups are free account operations. Their zero cost does not cover search requests.
- Official sources: [Source 1](https://liner.com/developers/docs/pricing), [Source 2](https://liner.com/developers/docs/quick-start)

<a id="octoparse"></a>

### Octoparse

**No confirmed free offer — excluded from the free catalog.**

- Reported allowance: No standing free hosted API allowance confirmed.
- Reported offer type: No free offer reported
- Registration: Required; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: Account and API key required; regional and identity conditions not confirmed.
- Overage: Check account billing settings before enabling paid usage.
- Notes: Free desktop extraction is distinct from hosted API access. Pricing lists Data Export API on Standard and Advanced API on Professional; confirm trial API eligibility.
- Official sources: [Source 1](https://www.octoparse.com/pricing)

## Retired offers

<a id="bing-search"></a>

### Bing Search APIs

**Retired — unavailable as a current API offer.**

- Reported allowance: Retired on 2025-08-11.
- Reported offer type: No free offer reported
- Registration: Required; credit card: Unknown.
- Last verified: 2026-11-06.
- Eligibility: Check provider signup and regional terms.
- Overage: Not applicable; service retired.
- Notes: Legacy Bing Search APIs are unavailable. Azure grounding products are separate and must not inherit old free-tier claims.
- Official sources: [Source 1](https://learn.microsoft.com/en-us/lifecycle/announcements/bing-search-api-retirement)

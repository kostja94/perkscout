# PerkScout

**Find free APIs, extra credits and membership benefits by product.**

See who qualifies, whether you can use your own API key, and what happens when a quota runs out.

**[Explore the catalog →](CATALOG.md#browse)** · [Check my subscription perks](CATALOG.md#subscription-perks)

<a id="for-agents"></a>
**For agents:** [Raw JSON catalog](https://raw.githubusercontent.com/kostja94/perkscout/main/data/resources.json) · [Schema and review rules](CONTRIBUTING.md) · [Query examples](#query-the-catalog)

Current offers: **117** · Providers: **77**. See official sources and review dates in each entry.

## Browse by product

[OpenAI](products/openai.md) · [Google](products/google.md) · [Lenny's Newsletter](products/lenny.md) · [Meta](products/meta.md) · [Revolut](products/revolut.md) · [OpenRouter](products/openrouter.md)

[All providers and products](CATALOG.md#providers) · [Pending reviews](CATALOG.md#pending-review)

### Illustrated guides

- [ChatGPT Pro API credits](products/openai.md#guide-chatgpt-pro-api)
- [ChatGPT Adobe plugin promotion](products/openai.md#guide-chatgpt-adobe-promo)
- [Codex for Students](products/openai.md#guide-codex-students)
- [Lenny’s Product Pass](products/lenny.md#guide-lenny-product-pass)

## What happens if my script keeps running?

**Cloudflare Workers AI** — Free requests fail after the allowance. Workers Paid bills USD 0.011 per additional 1,000 neurons.

[See the free allowance and how to get an API token →](CATALOG.md#cloudflare-workers-ai)

## Find an offer for your project

| I want to… | Start here |
| --- | --- |
| Call a language model from my app | [LLM APIs](CATALOG.md#llm) |
| Add search or read a web page | [Web search](CATALOG.md#web-search) · [URL fetching](CATALOG.md#url-fetch) |
| Scrape a site or automate a browser | [Web scraping](CATALOG.md#web-scraping) · [Hosted browsers](CATALOG.md#browser-infrastructure) |
| Check a plan I already pay for | [Subscription perks](CATALOG.md#subscription-perks) |
| Fund infrastructure for a project | [Cloud credits](CATALOG.md#cloud-credits) |

[Browse by provider](CATALOG.md#providers) · [Compare signup and billing conditions](CATALOG.md#browse-by-conditions)

## How we check offers

We check eligibility, allowances and billing terms against official sources and flag unknown conditions. Entries due for another check move to [pending review](CATALOG.md#pending-review).

Found a new offer or a billing rule that changed? [Suggest an update with the official source](CONTRIBUTING.md).

<a id="query-the-catalog"></a>
<details>
<summary>Query the catalog with Python</summary>

From the repository root with Python 3.11+:

```sh
python scripts/build.py --query --category llm --credit-card not-required
python scripts/build.py --query --provider Google --client "Antigravity CLI"
python scripts/build.py --query --brand OpenAI
```

The CLI returns current offers by default. The [JSON file](data/resources.json) also includes historical records. To include those in a query, use `--status all` and inspect `effective_status`.

The card filter means no **additional** card is required. Some offers require a paid subscription. Read `eligibility` and `overage` for the plan before concluding that calls stop at the limit. Client filters match documented access routes only.

</details>

[Search and fetch audit](AUDIT.md) · [MIT license](LICENSE)

<details>
<summary>Links from earlier catalog editions</summary>

- <a id="browse"></a>[Browse](CATALOG.md#browse)
- <a id="how-to-read-this-list"></a>[How to read this list](CATALOG.md#how-to-read-this-list)
- <a id="web-search"></a>[Web Search](CATALOG.md#web-search)
- <a id="web-scraping"></a>[Web Scraping](CATALOG.md#web-scraping)
- <a id="url-fetch"></a>[URL Fetch](CATALOG.md#url-fetch)
- <a id="browser-infrastructure"></a>[Browser Infrastructure](CATALOG.md#browser-infrastructure)
- <a id="site-search"></a>[Site Search](CATALOG.md#site-search)
- <a id="web-data"></a>[Web Data](CATALOG.md#web-data)
- <a id="llm"></a>[LLM](CATALOG.md#llm)
- <a id="multimodal"></a>[Multimodal](CATALOG.md#multimodal)
- <a id="embeddings"></a>[Embeddings](CATALOG.md#embeddings)
- <a id="subscription-perks"></a>[Subscription Perks](CATALOG.md#subscription-perks)
- <a id="cloud-credits"></a>[Cloud Credits](CATALOG.md#cloud-credits)
- <a id="developer-tools"></a>[Developer Tools](CATALOG.md#developer-tools)
- <a id="browse-by-conditions"></a>[Browse by conditions](CATALOG.md#browse-by-conditions)
- <a id="offer-details"></a>[Offer details](CATALOG.md#offer-details)
- <a id="pending-review"></a>[Pending review](CATALOG.md#pending-review)
- <a id="no-confirmed-free-offer"></a>[No confirmed free offer](CATALOG.md#no-confirmed-free-offer)
- <a id="retired-offers"></a>[Retired offers](CATALOG.md#retired-offers)
- <a id="search-and-fetch-audit-coverage"></a>[Search and fetch audit coverage](AUDIT.md)
- <a id="contribute"></a>[Contribute](CONTRIBUTING.md)
- <a id="license"></a>[License](LICENSE)
- <a id="ahrefs-test"></a>[Ahrefs API test queries](CATALOG.md#ahrefs-test) (paid subscription required)
- <a id="algolia"></a>[Algolia Free Plan](CATALOG.md#algolia)
- <a id="aliyun-model-studio"></a>[Alibaba Cloud Model Studio free inference (Beijing)](CATALOG.md#aliyun-model-studio)
- <a id="aws-activate"></a>[Amazon Web Services Activate credits for Bedrock](CATALOG.md#aws-activate)
- <a id="andi"></a>[Andi Search API](CATALOG.md#andi)
- <a id="apify"></a>[Apify](CATALOG.md#apify)
- <a id="baidu-qianfan"></a>[Baidu AI Cloud Qianfan new-user inference](CATALOG.md#baidu-qianfan)
- <a id="baidu-search"></a>[Baidu AI Search](CATALOG.md#baidu-search) (pending review)
- <a id="baseten-startups"></a>[Baseten Startup Model API credits](CATALOG.md#baseten-startups)
- <a id="bing-search"></a>[Bing Search APIs](CATALOG.md#bing-search) (retired)
- <a id="bocha"></a>[Bocha (博查)](CATALOG.md#bocha)
- <a id="brave"></a>[Brave Search API](CATALOG.md#brave)
- <a id="brightdata"></a><a id="brightdata-mcp"></a><a id="brightdata-browser"></a><a id="brightdata-unlocker"></a><a id="brightdata-scraper"></a><a id="brightdata-agent-browser"></a>[Bright Data shared account credits](CATALOG.md#brightdata)
- <a id="browse-ai"></a>[Browse AI](CATALOG.md#browse-ai)
- <a id="browser-use"></a>[Browser Use Cloud](CATALOG.md#browser-use)
- <a id="browserbase"></a>[Browserbase Free Plan](CATALOG.md#browserbase)
- <a id="browserbeam"></a>[Browserbeam](CATALOG.md#browserbeam)
- <a id="browserless"></a>[Browserless](CATALOG.md#browserless)
- <a id="builtwith"></a>[BuiltWith Free API](CATALOG.md#builtwith)
- <a id="ceramic"></a>[Ceramic Search](CATALOG.md#ceramic)
- <a id="cerebras-trial"></a>[Cerebras Inference trial](CATALOG.md#cerebras-trial)
- <a id="chatgpt-adobe-promo"></a>[ChatGPT Adobe plugin promotion](CATALOG.md#chatgpt-adobe-promo) (paid subscription required)
- <a id="chatgpt-business-api"></a>[ChatGPT Business API credits](CATALOG.md#chatgpt-business-api) (paid subscription required)
- <a id="chatgpt-desktop-referrals"></a>[ChatGPT Desktop referrals](CATALOG.md#chatgpt-desktop-referrals)
- <a id="chatgpt-veterans"></a>[ChatGPT Plus for US service members](CATALOG.md#chatgpt-veterans)
- <a id="chatgpt-pro-api"></a>[ChatGPT Pro API credits](CATALOG.md#chatgpt-pro-api) (paid subscription required)
- <a id="chatgpt-academic-researchers"></a>[ChatGPT for Academic Researchers](CATALOG.md#chatgpt-academic-researchers)
- <a id="chatgpt-trial-invite"></a>[ChatGPT subscription invitations](CATALOG.md#chatgpt-trial-invite)
- <a id="claude-individual-api"></a>[Claude Max and Ultra API credits](CATALOG.md#claude-individual-api) (paid subscription required)
- <a id="claude-team-api"></a>[Claude Team API credits](CATALOG.md#claude-team-api) (paid subscription required)
- <a id="claude-search"></a>[Claude Web Search](CATALOG.md#claude-search) (no confirmed free offer)
- <a id="cloudflare-browser-run"></a>[Cloudflare Browser Run](CATALOG.md#cloudflare-browser-run)
- <a id="cloudflare-workers-ai"></a>[Cloudflare Workers AI](CATALOG.md#cloudflare-workers-ai)
- <a id="codex-students"></a>[Codex for Students](CATALOG.md#codex-students)
- <a id="cohere-trial-key"></a>[Cohere Trial API key](CATALOG.md#cohere-trial-key)
- <a id="consensus"></a>[Consensus API](CATALOG.md#consensus)
- <a id="deepseek-search"></a>[DeepSeek Search and Fetch](CATALOG.md#deepseek-search) (no confirmed free offer)
- <a id="doubao-search"></a>[Doubao Search (豆包搜索)](CATALOG.md#doubao-search)
- <a id="exa"></a>[Exa](CATALOG.md#exa)
- <a id="google-one-flow"></a>[Extra Google Flow credits via Google One](CATALOG.md#google-one-flow) (paid subscription required)
- <a id="felo-api"></a>[Felo v2 search-grounded chat and web extraction](CATALOG.md#felo-api)
- <a id="firecrawl"></a>[Firecrawl](CATALOG.md#firecrawl)
- <a id="glm-search"></a>[GLM Web Search](CATALOG.md#glm-search) (no confirmed free offer)
- <a id="gemini-grounding-free"></a>[Gemini Flash free-tier grounding](CATALOG.md#gemini-grounding-free)
- <a id="gemini-grounding"></a>[Gemini Google Search grounding](CATALOG.md#gemini-grounding)
- <a id="google-one-notebook"></a>[Gemini Notebook (formerly NotebookLM) via Google One](CATALOG.md#google-one-notebook) (paid subscription required)
- <a id="google-ai-pro-cloud-credit"></a>[Google AI Pro monthly developer credits](CATALOG.md#google-ai-pro-cloud-credit) (paid subscription required)
- <a id="google-ai-ultra-20x"></a>[Google AI Ultra 20x developer credits](CATALOG.md#google-ai-ultra-20x) (paid subscription required)
- <a id="google-ai-ultra-5x"></a>[Google AI Ultra 5x developer credits](CATALOG.md#google-ai-ultra-5x) (paid subscription required)
- <a id="google-ai-ultra-agent-pilot"></a>[Google AI Ultra third-party coding agent pilot](CATALOG.md#google-ai-ultra-agent-pilot) (paid subscription required)
- <a id="google-cloud-welcome"></a>[Google Cloud welcome credit](CATALOG.md#google-cloud-welcome)
- <a id="google-cse"></a>[Google Custom Search JSON API](CATALOG.md#google-cse)
- <a id="flow-daily"></a>[Google Flow daily allowance](CATALOG.md#flow-daily)
- <a id="gemini"></a>[Google Gemini API](CATALOG.md#gemini)
- <a id="grok-bot-referral"></a>[Grok Bot referral credits](CATALOG.md#grok-bot-referral) (paid subscription required)
- <a id="grok-bot-build"></a>[Grok Bot with legacy Cursor / Grok Build](CATALOG.md#grok-bot-build) (paid subscription required)
- <a id="groqcloud"></a>[GroqCloud Free](CATALOG.md#groqcloud)
- <a id="huggingface-compute"></a>[Hugging Face Subscription compute credits](CATALOG.md#huggingface-compute) (paid subscription required)
- <a id="hyperbrowser"></a>[Hyperbrowser](CATALOG.md#hyperbrowser)
- <a id="inference-net-welcome"></a>[Inference.net First-payment bonus](CATALOG.md#inference-net-welcome)
- <a id="inference-net-oss"></a>[Inference.net Open-source compute grant](CATALOG.md#inference-net-oss)
- <a id="jina-reader"></a>[Jina Reader (no key)](CATALOG.md#jina-reader)
- <a id="jina-key"></a>[Jina Search Foundation (free key)](CATALOG.md#jina-key)
- <a id="keenable"></a>[Keenable Search API](CATALOG.md#keenable)
- <a id="keenable-keyless"></a>[Keenable keyless access](CATALOG.md#keenable-keyless)
- <a id="kernel"></a>[Kernel](CATALOG.md#kernel)
- <a id="kimi-trial"></a>[Kimi API first top-up voucher](CATALOG.md#kimi-trial)
- <a id="kimi-search"></a>[Kimi Web Search](CATALOG.md#kimi-search) (no confirmed free offer)
- <a id="llmlayer"></a>[LLMLayer](CATALOG.md#llmlayer)
- <a id="lenny-product-pass"></a>[Lenny’s Product Pass](CATALOG.md#lenny-product-pass) (paid subscription required)
- <a id="lightpanda"></a>[Lightpanda Cloud](CATALOG.md#lightpanda)
- <a id="liner"></a>[Liner Search API](CATALOG.md#liner) (no confirmed free offer)
- <a id="linkup"></a>[Linkup](CATALOG.md#linkup)
- <a id="lovable-referral"></a>[Lovable referral rewards](CATALOG.md#lovable-referral)
- <a id="lovable-workspace-grants"></a>[Lovable workspace grants](CATALOG.md#lovable-workspace-grants)
- <a id="manus-daily"></a>[Manus daily credits](CATALOG.md#manus-daily)
- <a id="manus-signup"></a>[Manus signup credits](CATALOG.md#manus-signup)
- <a id="meilisearch"></a>[Meilisearch Cloud](CATALOG.md#meilisearch)
- <a id="meta-muse-paid"></a>[Meta Muse Power and Max](CATALOG.md#meta-muse-paid) (paid subscription required)
- <a id="meta-muse-free"></a>[Meta Muse free weekly usage](CATALOG.md#meta-muse-free)
- <a id="muse-referral"></a>[Meta Muse referral rewards](CATALOG.md#muse-referral) (pending review)
- <a id="mistral-search"></a>[Mistral Websearch](CATALOG.md#mistral-search) (no confirmed free offer)
- <a id="modelscope-inference"></a>[ModelScope API Inference](CATALOG.md#modelscope-inference)
- <a id="nvidia-build"></a>[NVIDIA Build developer API](CATALOG.md#nvidia-build)
- <a id="nebius-token-factory"></a>[Nebius Token Factory trial](CATALOG.md#nebius-token-factory)
- <a id="netlify-ai-gateway"></a>[Netlify AI Gateway](CATALOG.md#netlify-ai-gateway)
- <a id="nimble"></a>[Nimble](CATALOG.md#nimble)
- <a id="octoparse"></a>[Octoparse](CATALOG.md#octoparse) (no confirmed free offer)
- <a id="openai-data-sharing"></a>[OpenAI API data-sharing incentive](CATALOG.md#openai-data-sharing)
- <a id="openai-codex-for-oss"></a>[OpenAI Codex for Open Source](CATALOG.md#openai-codex-for-oss)
- <a id="openai-search"></a>[OpenAI Web Search](CATALOG.md#openai-search) (no confirmed free offer)
- <a id="openrouter-search"></a>[OpenRouter Web Search](CATALOG.md#openrouter-search) (no confirmed free offer)
- <a id="openrouter"></a>[OpenRouter free models](CATALOG.md#openrouter)
- <a id="outcrawl"></a>[Outcrawl](CATALOG.md#outcrawl)
- <a id="oxylabs"></a>[Oxylabs Web API](CATALOG.md#oxylabs)
- <a id="parallel"></a>[Parallel Developer API](CATALOG.md#parallel)
- <a id="parallel-mcp"></a>[Parallel Personal MCP](CATALOG.md#parallel-mcp)
- <a id="perplexity"></a>[Perplexity Search API](CATALOG.md#perplexity) (no confirmed free offer)
- <a id="lenny-google-ai-pro"></a>[Product Pass Insider → Google AI Pro](CATALOG.md#lenny-google-ai-pro) (paid subscription required)
- <a id="lenny-openrouter"></a>[Product Pass Insider → OpenRouter](CATALOG.md#lenny-openrouter) (paid subscription required)
- <a id="revolut-go-metal"></a>[Revolut Metal in Germany](CATALOG.md#revolut-go-metal) (paid subscription required)
- <a id="revolut-go-premium"></a>[Revolut Premium in Germany](CATALOG.md#revolut-go-premium) (paid subscription required)
- <a id="revolut-go-invite"></a>[Revolut Standard or Plus invitation](CATALOG.md#revolut-go-invite)
- <a id="revolut-go-ultra"></a>[Revolut Ultra in Germany](CATALOG.md#revolut-go-ultra) (paid subscription required)
- <a id="sambanova-cloud"></a>[SambaNova Cloud Free](CATALOG.md#sambanova-cloud)
- <a id="sarvam-signup"></a>[Sarvam AI Model APIs signup credit](CATALOG.md#sarvam-signup)
- <a id="scraperapi"></a>[ScraperAPI](CATALOG.md#scraperapi)
- <a id="scrapingbee"></a>[ScrapingBee](CATALOG.md#scrapingbee)
- <a id="search1"></a>[Search1API](CATALOG.md#search1)
- <a id="searchx"></a>[SearchX](CATALOG.md#searchx)
- <a id="searlo"></a>[Searlo](CATALOG.md#searlo)
- <a id="serpapi"></a>[SerpApi](CATALOG.md#serpapi)
- <a id="serper"></a>[Serper](CATALOG.md#serper)
- <a id="siliconflow-free"></a>[SiliconFlow Free inference models (China)](CATALOG.md#siliconflow-free)
- <a id="tavily"></a>[Tavily](CATALOG.md#tavily)
- <a id="tencent-tokenhub"></a>[Tencent Cloud TokenHub new-user trial](CATALOG.md#tencent-tokenhub)
- <a id="tencent-search"></a>[Tencent Yuanbao Search / WSA](CATALOG.md#tencent-search) (no confirmed free offer)
- <a id="tinyfetch"></a>[TinyFish TinyFetch](CATALOG.md#tinyfetch)
- <a id="tinysearch"></a>[TinyFish TinySearch](CATALOG.md#tinysearch)
- <a id="unsearch"></a>[UnSearch](CATALOG.md#unsearch)
- <a id="unifuncs"></a>[UniFuncs](CATALOG.md#unifuncs) (no confirmed free offer)
- <a id="upstage-startups"></a>[Upstage Startup Solar API credits](CATALOG.md#upstage-startups)
- <a id="vercel-ai-gateway"></a>[Vercel AI Gateway](CATALOG.md#vercel-ai-gateway)
- <a id="vercel-nemotron-free"></a>[Vercel AI Gateway free Nemotron endpoint](CATALOG.md#vercel-nemotron-free)
- <a id="volcengine-ark"></a>[Volcengine Ark free inference](CATALOG.md#volcengine-ark)
- <a id="voyage-ai"></a>[Voyage AI retrieval models](CATALOG.md#voyage-ai)
- <a id="webpeel"></a>[WebPeel](CATALOG.md#webpeel) (pending review)
- <a id="you-signup"></a>[You.com API signup credits](CATALOG.md#you-signup)
- <a id="you"></a>[You.com free MCP](CATALOG.md#you)
- <a id="youtube"></a>[YouTube Data API v3](CATALOG.md#youtube)
- <a id="glm-flash"></a>[Zhipu GLM-4.7-Flash](CATALOG.md#glm-flash)
- <a id="zyte"></a>[Zyte API](CATALOG.md#zyte)
- <a id="fal"></a>[fal Startup Program](CATALOG.md#fal)
- <a id="xai-search"></a>[xAI Web Search](CATALOG.md#xai-search) (no confirmed free offer)

</details>

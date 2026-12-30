# PerkScout: Free APIs, AI Credits & Subscription Perks

[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE) [![Validate](https://github.com/kostja94/perkscout/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/kostja94/perkscout/actions/workflows/validate.yml) [![Stars](https://img.shields.io/github/stars/kostja94/perkscout?style=social)](https://github.com/kostja94/perkscout/stargazers) [![Last commit](https://img.shields.io/github/last-commit/kostja94/perkscout/main)](https://github.com/kostja94/perkscout/commits/main/)

Current offers: **149** · Providers: **66** · [All offers →](CATALOG.md#browse)

**Explore** · [All collections](CATALOG.md#find-a-perk) · [Students](CATALOG.md#students) · [Startups](CATALOG.md#startups) · [Open source](CATALOG.md#open-source) · [Sign-up bonuses](CATALOG.md#sign-up-bonuses) · [Bonus campaigns](CATALOG.md#bonus-campaigns) · [Discounts](CATALOG.md#discounts) · [Invites & referrals](CATALOG.md#invites--referrals) · [China Zone](CATALOG.md#china-zone)

The featured index covers global providers. The full catalog also includes China Zone and entries awaiting regional classification.

<table>
<tr><td align="center" width="25%"><a href="products/openai.md"><img src="products/logos/openai.svg" width="44" height="44" alt=""><br><strong>OpenAI</strong></a><br><sub>14 offers</sub></td><td align="center" width="25%"><a href="products/claude.md"><img src="products/logos/claude-ai.svg" width="44" height="44" alt=""><br><strong>Claude</strong></a><br><sub>7 offers</sub></td><td align="center" width="25%"><a href="products/google.md"><img src="products/logos/google.svg" width="44" height="44" alt=""><br><strong>Google</strong></a><br><sub>14 offers</sub></td><td align="center" width="25%"><a href="products/github.md"><img src="products/logos/github.svg" width="44" height="44" alt=""><br><strong>GitHub</strong></a><br><sub>7 offers</sub></td></tr>
<tr><td align="center" width="25%"><a href="products/cursor.md"><img src="products/logos/cursor.svg" width="44" height="44" alt=""><br><strong>Cursor</strong></a><br><sub>2 offers</sub></td><td align="center" width="25%"><a href="products/perplexity.md"><img src="products/logos/perplexity.svg" width="44" height="44" alt=""><br><strong>Perplexity</strong></a><br><sub>4 offers</sub></td><td align="center" width="25%"><a href="products/meta.md"><img src="products/logos/meta.svg" width="44" height="44" alt=""><br><strong>Meta Muse</strong></a><br><sub>2 offers</sub></td><td align="center" width="25%"><a href="products/openrouter.md"><img src="products/logos/openrouter.svg" width="44" height="44" alt=""><br><strong>OpenRouter</strong></a><br><sub>2 offers</sub></td></tr>
</table>

**Membership bundles**  ·  [Lenny’s Product Pass](products/lenny.md)  ·  [Revolut](products/revolut.md)

[All products](products/index.md)  ·  [My referral codes](products/referrals.md)  ·  [Subscription perks](CATALOG.md#subscription-perks)  ·  [Billing conditions](CATALOG.md#browse-by-conditions)

## Ending soon

- **03 Jan 2027** · [Claude holiday usage boost](CATALOG.md#claude-holiday-2026) (paid subscription required)
- **09 Jan 2027** · [Google AI Ultra third-party coding agent pilot](CATALOG.md#google-ai-ultra-agent-pilot) (paid subscription required)

## Step-by-step guides

| I want to… | Start here |
|---|---|
| Use my student status | [Codex for Students](products/openai.md#guide-codex-students) · [GitHub Student Developer Pack](products/github.md#guide-github-student-pack) · [Education Pro](products/perplexity.md#guide-perplexity-education) |
| Claim API credits | [ChatGPT Pro API credits](products/openai.md#guide-chatgpt-pro-api) · [Claude Max and Ultra API credits](products/claude.md#guide-claude-individual-api) |
| Build software | [Claude for Open Source](products/claude.md#guide-claude-oss) · [Personal Codespaces allowance](products/github.md#guide-github-codespaces) · [Cursor / Grok Build Free](products/cursor.md#guide-cursor-build-free) |
| Redeem a partner benefit | [ChatGPT Adobe plugin promotion](products/openai.md#guide-chatgpt-adobe-promo) · [Lenny’s Product Pass](products/lenny.md#guide-lenny-product-pass) · [HP Windows device offer](products/perplexity.md#guide-perplexity-hp) |

<details><summary>What happens if my script keeps running?</summary>

**Cloudflare Workers AI** — Free requests fail after the allowance. Workers Paid bills USD 0.011 per additional 1,000 neurons.

[See the free allowance and how to get an API token →](CATALOG.md#cloudflare-workers-ai)

</details>

<details><summary>Browse APIs and infrastructure by task</summary>

| I want to… | Start here |
| --- | --- |
| Call a language model from my app | [LLM APIs](CATALOG.md#llm) |
| Add search or read a web page | [Web search](CATALOG.md#web-search) · [URL fetching](CATALOG.md#url-fetch) |
| Scrape a site or automate a browser | [Web scraping](CATALOG.md#web-scraping) · [Hosted browsers](CATALOG.md#browser-infrastructure) |
| Check a plan I already pay for | [Subscription perks](CATALOG.md#subscription-perks) |
| Fund infrastructure for a project | [Cloud credits](CATALOG.md#cloud-credits) |

[Browse by provider](CATALOG.md#providers)

</details>

<details><summary>Review policy and contributions</summary>

We check eligibility, allowances and billing terms against official sources and flag unknown conditions. Entries due for another check move to [pending review](CATALOG.md#pending-review).

Found a new offer or a billing rule that changed? [Suggest an update with the official source](CONTRIBUTING.md).

</details>

<a id="for-agents"></a>
<a id="query-the-catalog"></a>
<details><summary>For developers and agents · JSON, CLI and examples</summary>

[Raw JSON catalog](https://raw.githubusercontent.com/kostja94/perkscout/main/data/resources.json) · [Schema](CONTRIBUTING.md)

From the repository root with Python 3.11+:

```sh
python scripts/build.py --query --category llm --credit-card not-required
python scripts/build.py --query --provider Google --client "Antigravity CLI"
python scripts/build.py --query --brand OpenAI
```

The CLI returns current offers by default. The [JSON file](data/resources.json) also includes historical records. To include those in a query, use `--status all` and inspect `effective_status`.

The card filter means no **additional** card is required. Some offers require a paid subscription. Read `eligibility` and `overage` for the plan before concluding that calls stop at the limit. Client filters match documented access routes only.

</details>

[Suggest an offer](CONTRIBUTING.md) · [Audit](AUDIT.md) · [License](LICENSE) · [Logo credits](products/logos/sources.json)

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
- <a id="perplexity-api-welcome"></a>[API sign-up credit](CATALOG.md#perplexity-api-welcome)
- <a id="github-actions"></a>[Actions compute and artifact storage](CATALOG.md#github-actions)
- <a id="ahrefs-test"></a>[Ahrefs API test queries](CATALOG.md#ahrefs-test) (paid subscription required)
- <a id="perplexity-airtel"></a>[Airtel India promotion](CATALOG.md#perplexity-airtel) (retired)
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
- <a id="lenny-brain-fm"></a>[Brain.fm](CATALOG.md#lenny-brain-fm) (paid subscription required)
- <a id="brave"></a>[Brave Search API](CATALOG.md#brave)
- <a id="brightdata"></a><a id="brightdata-mcp"></a><a id="brightdata-browser"></a><a id="brightdata-unlocker"></a><a id="brightdata-scraper"></a><a id="brightdata-agent-browser"></a>[Bright Data shared account credits](CATALOG.md#brightdata)
- <a id="browse-ai"></a>[Browse AI](CATALOG.md#browse-ai)
- <a id="browser-use"></a>[Browser Use Cloud](CATALOG.md#browser-use)
- <a id="browserbase"></a>[Browserbase Free Plan](CATALOG.md#browserbase)
- <a id="browserbeam"></a>[Browserbeam](CATALOG.md#browserbeam)
- <a id="browserless"></a>[Browserless](CATALOG.md#browserless)
- <a id="builtwith"></a>[BuiltWith Free API](CATALOG.md#builtwith)
- <a id="cursor-campus"></a>[Campus promotions](CATALOG.md#cursor-campus) (pending review)
- <a id="ceramic"></a>[Ceramic Search](CATALOG.md#ceramic)
- <a id="cerebras-trial"></a>[Cerebras Inference trial](CATALOG.md#cerebras-trial)
- <a id="chatgpt-adobe-promo"></a>[ChatGPT Adobe plugin promotion](CATALOG.md#chatgpt-adobe-promo) (paid subscription required)
- <a id="chatgpt-business-api"></a>[ChatGPT Business API credits](CATALOG.md#chatgpt-business-api) (paid subscription required)
- <a id="chatgpt-desktop-referrals"></a>[ChatGPT Desktop referrals](CATALOG.md#chatgpt-desktop-referrals)
- <a id="chatgpt-veterans"></a>[ChatGPT Plus for US service members](CATALOG.md#chatgpt-veterans)
- <a id="chatgpt-pro-api"></a>[ChatGPT Pro API credits](CATALOG.md#chatgpt-pro-api) (paid subscription required)
- <a id="chatgpt-academic-researchers"></a>[ChatGPT for Academic Researchers](CATALOG.md#chatgpt-academic-researchers)
- <a id="chatgpt-trial-invite"></a>[ChatGPT subscription invitations](CATALOG.md#chatgpt-trial-invite)
- <a id="claude-free"></a>[Claude Free](CATALOG.md#claude-free)
- <a id="claude-individual-api"></a>[Claude Max and Ultra API credits](CATALOG.md#claude-individual-api) (paid subscription required)
- <a id="claude-team-api"></a>[Claude Team API credits](CATALOG.md#claude-team-api) (paid subscription required)
- <a id="claude-search"></a>[Claude Web Search](CATALOG.md#claude-search) (no confirmed free offer)
- <a id="claude-nonprofit"></a>[Claude for Nonprofits](CATALOG.md#claude-nonprofit) (paid discount)
- <a id="claude-oss"></a>[Claude for Open Source](CATALOG.md#claude-oss)
- <a id="claude-holiday-2026"></a>[Claude holiday usage boost](CATALOG.md#claude-holiday-2026) (paid subscription required)
- <a id="cloudflare-browser-run"></a>[Cloudflare Browser Run](CATALOG.md#cloudflare-browser-run)
- <a id="cloudflare-workers-ai"></a>[Cloudflare Workers AI](CATALOG.md#cloudflare-workers-ai)
- <a id="codex-students"></a>[Codex for Students](CATALOG.md#codex-students)
- <a id="cohere-trial-key"></a>[Cohere Trial API key](CATALOG.md#cohere-trial-key)
- <a id="consensus"></a>[Consensus API](CATALOG.md#consensus)
- <a id="copilot-free"></a>[Copilot Free](CATALOG.md#copilot-free)
- <a id="copilot-pro-community"></a>[Copilot Pro for teachers and maintainers](CATALOG.md#copilot-pro-community)
- <a id="copilot-student"></a>[Copilot Student](CATALOG.md#copilot-student)
- <a id="cursor-build-free"></a>[Cursor / Grok Build Free](CATALOG.md#cursor-build-free)
- <a id="lenny-customer-io"></a>[Customer.io · Essentials](CATALOG.md#lenny-customer-io) (paid subscription required)
- <a id="cutout-pro-referral"></a>[Cutout.Pro referral rewards](CATALOG.md#cutout-pro-referral)
- <a id="deepseek-search"></a>[DeepSeek Search and Fetch](CATALOG.md#deepseek-search) (no confirmed free offer)
- <a id="doubao-search"></a>[Doubao Search (豆包搜索)](CATALOG.md#doubao-search)
- <a id="perplexity-education"></a>[Education Pro](CATALOG.md#perplexity-education) (paid discount)
- <a id="lenny-elevenlabs"></a>[ElevenLabs · Creator](CATALOG.md#lenny-elevenlabs) (paid subscription required)
- <a id="exa"></a>[Exa](CATALOG.md#exa)
- <a id="google-one-flow"></a>[Extra Google Flow credits via Google One](CATALOG.md#google-one-flow) (paid subscription required)
- <a id="felo-api"></a>[Felo v2 search-grounded chat and web extraction](CATALOG.md#felo-api)
- <a id="lenny-fin"></a>[Fin · Fin AI Agent and Fin Advanced](CATALOG.md#lenny-fin) (paid subscription required)
- <a id="firecrawl"></a>[Firecrawl](CATALOG.md#firecrawl)
- <a id="lenny-framer"></a>[Framer · Pro](CATALOG.md#lenny-framer) (paid subscription required)
- <a id="glm-search"></a>[GLM Web Search](CATALOG.md#glm-search) (no confirmed free offer)
- <a id="lenny-gamma"></a>[Gamma · Pro](CATALOG.md#lenny-gamma) (paid subscription required)
- <a id="gemini-grounding-free"></a>[Gemini Flash free-tier grounding](CATALOG.md#gemini-grounding-free)
- <a id="gemini-grounding"></a>[Gemini Google Search grounding](CATALOG.md#gemini-grounding)
- <a id="google-one-notebook"></a>[Gemini Notebook (formerly NotebookLM) via Google One](CATALOG.md#google-one-notebook) (paid subscription required)
- <a id="github-student-pack"></a>[GitHub Student Developer Pack](CATALOG.md#github-student-pack)
- <a id="github-nonprofit"></a>[GitHub for Nonprofits](CATALOG.md#github-nonprofit)
- <a id="google-ai-pro-cloud-credit"></a>[Google AI Pro monthly developer credits](CATALOG.md#google-ai-pro-cloud-credit) (paid subscription required)
- <a id="google-ai-ultra-20x"></a>[Google AI Ultra 20x developer credits](CATALOG.md#google-ai-ultra-20x) (paid subscription required)
- <a id="google-ai-ultra-5x"></a>[Google AI Ultra 5x developer credits](CATALOG.md#google-ai-ultra-5x) (paid subscription required)
- <a id="google-ai-ultra-agent-pilot"></a>[Google AI Ultra third-party coding agent pilot](CATALOG.md#google-ai-ultra-agent-pilot) (paid subscription required)
- <a id="google-cloud-welcome"></a>[Google Cloud welcome credit](CATALOG.md#google-cloud-welcome)
- <a id="google-cse"></a>[Google Custom Search JSON API](CATALOG.md#google-cse)
- <a id="flow-daily"></a>[Google Flow daily allowance](CATALOG.md#flow-daily)
- <a id="gemini"></a>[Google Gemini API](CATALOG.md#gemini)
- <a id="lenny-granola"></a>[Granola · Business](CATALOG.md#lenny-granola) (paid subscription required)
- <a id="grok-bot-referral"></a>[Grok Bot referral credits](CATALOG.md#grok-bot-referral) (paid subscription required)
- <a id="grok-bot-build"></a>[Grok Bot with legacy Cursor / Grok Build](CATALOG.md#grok-bot-build) (paid subscription required)
- <a id="groqcloud"></a>[GroqCloud Free](CATALOG.md#groqcloud)
- <a id="perplexity-hp"></a>[HP Windows device offer](CATALOG.md#perplexity-hp)
- <a id="lenny-higgsfield"></a>[Higgsfield · Pro](CATALOG.md#lenny-higgsfield) (paid subscription required)
- <a id="huggingface-compute"></a>[Hugging Face Subscription compute credits](CATALOG.md#huggingface-compute) (paid subscription required)
- <a id="hyperbrowser"></a>[Hyperbrowser](CATALOG.md#hyperbrowser)
- <a id="inference-net-welcome"></a>[Inference.net First-payment bonus](CATALOG.md#inference-net-welcome)
- <a id="inference-net-oss"></a>[Inference.net Open-source compute grant](CATALOG.md#inference-net-oss)
- <a id="lenny-jam"></a>[Jam · Team](CATALOG.md#lenny-jam) (paid subscription required)
- <a id="jina-reader"></a>[Jina Reader (no key)](CATALOG.md#jina-reader)
- <a id="jina-key"></a>[Jina Search Foundation (free key)](CATALOG.md#jina-key)
- <a id="keenable"></a>[Keenable Search API](CATALOG.md#keenable)
- <a id="keenable-keyless"></a>[Keenable keyless access](CATALOG.md#keenable-keyless)
- <a id="kernel"></a>[Kernel](CATALOG.md#kernel)
- <a id="kimi-trial"></a>[Kimi API first top-up voucher](CATALOG.md#kimi-trial)
- <a id="kimi-search"></a>[Kimi Web Search](CATALOG.md#kimi-search) (no confirmed free offer)
- <a id="llmlayer"></a>[LLMLayer](CATALOG.md#llmlayer)
- <a id="lenny-langsmith"></a>[LangSmith · Plus](CATALOG.md#lenny-langsmith) (paid subscription required)
- <a id="lenny-product-pass"></a>[Lenny’s Product Pass](CATALOG.md#lenny-product-pass) (paid subscription required)
- <a id="lightpanda"></a>[Lightpanda Cloud](CATALOG.md#lightpanda)
- <a id="lenny-linear"></a>[Linear · Business](CATALOG.md#lenny-linear) (paid subscription required)
- <a id="liner"></a>[Liner Search API](CATALOG.md#liner) (no confirmed free offer)
- <a id="linkup"></a>[Linkup](CATALOG.md#linkup)
- <a id="lovable-referral"></a>[Lovable referral rewards](CATALOG.md#lovable-referral)
- <a id="lovable-workspace-grants"></a>[Lovable workspace grants](CATALOG.md#lovable-workspace-grants)
- <a id="lenny-lovable"></a>[Lovable · Pro](CATALOG.md#lenny-lovable) (paid subscription required)
- <a id="lenny-magic-patterns"></a>[Magic Patterns · Starter](CATALOG.md#lenny-magic-patterns) (paid subscription required)
- <a id="lenny-manus"></a>[Manus](CATALOG.md#lenny-manus) (paid subscription required)
- <a id="manus-daily"></a>[Manus daily credits](CATALOG.md#manus-daily)
- <a id="manus-signup"></a>[Manus signup credits](CATALOG.md#manus-signup)
- <a id="meilisearch"></a>[Meilisearch Cloud](CATALOG.md#meilisearch)
- <a id="lenny-mercury"></a>[Mercury · Personal](CATALOG.md#lenny-mercury) (paid subscription required)
- <a id="meta-muse-paid"></a>[Meta Muse Power and Max](CATALOG.md#meta-muse-paid) (paid subscription required)
- <a id="meta-muse-free"></a>[Meta Muse free weekly usage](CATALOG.md#meta-muse-free)
- <a id="muse-referral"></a>[Meta Muse referral rewards](CATALOG.md#muse-referral) (pending review)
- <a id="mistral-search"></a>[Mistral Websearch](CATALOG.md#mistral-search) (no confirmed free offer)
- <a id="lenny-mobbin"></a>[Mobbin · Team](CATALOG.md#lenny-mobbin) (paid subscription required)
- <a id="modelscope-inference"></a>[ModelScope API Inference](CATALOG.md#modelscope-inference)
- <a id="nvidia-build"></a>[NVIDIA Build developer API](CATALOG.md#nvidia-build)
- <a id="nebius-token-factory"></a>[Nebius Token Factory trial](CATALOG.md#nebius-token-factory)
- <a id="netlify-ai-gateway"></a>[Netlify AI Gateway](CATALOG.md#netlify-ai-gateway)
- <a id="nimble"></a>[Nimble](CATALOG.md#nimble)
- <a id="lenny-notion"></a>[Notion · Business](CATALOG.md#lenny-notion) (paid subscription required)
- <a id="octoparse"></a>[Octoparse](CATALOG.md#octoparse) (no confirmed free offer)
- <a id="openai-data-sharing"></a>[OpenAI API data-sharing incentive](CATALOG.md#openai-data-sharing)
- <a id="openai-codex-for-oss"></a>[OpenAI Codex for Open Source](CATALOG.md#openai-codex-for-oss)
- <a id="openai-search"></a>[OpenAI Web Search](CATALOG.md#openai-search) (no confirmed free offer)
- <a id="openrouter-search"></a>[OpenRouter Web Search](CATALOG.md#openrouter-search) (no confirmed free offer)
- <a id="openrouter"></a>[OpenRouter free models](CATALOG.md#openrouter)
- <a id="outcrawl"></a>[Outcrawl](CATALOG.md#outcrawl)
- <a id="oxylabs"></a>[Oxylabs Web API](CATALOG.md#oxylabs)
- <a id="lenny-pangram"></a>[Pangram · Professional](CATALOG.md#lenny-pangram) (paid subscription required)
- <a id="parallel"></a>[Parallel Developer API](CATALOG.md#parallel)
- <a id="parallel-mcp"></a>[Parallel Personal MCP](CATALOG.md#parallel-mcp)
- <a id="claude-startup-vc"></a>[Partner VC startup grants](CATALOG.md#claude-startup-vc)
- <a id="perplexity"></a>[Perplexity Search API](CATALOG.md#perplexity) (no confirmed free offer)
- <a id="github-codespaces"></a>[Personal Codespaces allowance](CATALOG.md#github-codespaces)
- <a id="lenny-ploy"></a>[Ploy · Starter](CATALOG.md#lenny-ploy) (paid subscription required)
- <a id="pollo-ai-referral"></a>[Pollo AI referral rewards](CATALOG.md#pollo-ai-referral)
- <a id="lenny-posthog"></a>[PostHog · Scale](CATALOG.md#lenny-posthog) (paid subscription required)
- <a id="lenny-google-ai-pro"></a>[Product Pass Insider → Google AI Pro](CATALOG.md#lenny-google-ai-pro) (paid subscription required)
- <a id="lenny-openrouter"></a>[Product Pass Insider → OpenRouter](CATALOG.md#lenny-openrouter) (paid subscription required)
- <a id="promeai-referral"></a>[PromeAI referral rewards](CATALOG.md#promeai-referral)
- <a id="lenny-railway"></a>[Railway · Hobby](CATALOG.md#lenny-railway) (paid subscription required)
- <a id="lenny-readwise"></a>[Readwise · Readwise and Reader](CATALOG.md#lenny-readwise) (paid subscription required)
- <a id="lenny-replit"></a>[Replit · Core](CATALOG.md#lenny-replit) (paid subscription required)
- <a id="lenny-resend"></a>[Resend · Transactional Pro](CATALOG.md#lenny-resend) (paid subscription required)
- <a id="revolut-go-metal"></a>[Revolut Metal in Germany](CATALOG.md#revolut-go-metal) (paid subscription required)
- <a id="revolut-go-premium"></a>[Revolut Premium in Germany](CATALOG.md#revolut-go-premium) (paid subscription required)
- <a id="revolut-go-invite"></a>[Revolut Standard or Plus invitation](CATALOG.md#revolut-go-invite)
- <a id="revolut-go-ultra"></a>[Revolut Ultra in Germany](CATALOG.md#revolut-go-ultra) (paid subscription required)
- <a id="lenny-runway"></a>[Runway · Pro](CATALOG.md#lenny-runway) (paid subscription required)
- <a id="sambanova-cloud"></a>[SambaNova Cloud Free](CATALOG.md#sambanova-cloud)
- <a id="sarvam-signup"></a>[Sarvam AI Model APIs signup credit](CATALOG.md#sarvam-signup)
- <a id="scraperapi"></a>[ScraperAPI](CATALOG.md#scraperapi)
- <a id="scrapingbee"></a>[ScrapingBee](CATALOG.md#scrapingbee)
- <a id="search1"></a>[Search1API](CATALOG.md#search1)
- <a id="searchx"></a>[SearchX](CATALOG.md#searchx)
- <a id="searlo"></a>[Searlo](CATALOG.md#searlo)
- <a id="lenny-sentry"></a>[Sentry · Team](CATALOG.md#lenny-sentry) (paid subscription required)
- <a id="serpapi"></a>[SerpApi](CATALOG.md#serpapi)
- <a id="serper"></a>[Serper](CATALOG.md#serper)
- <a id="siliconflow-free"></a>[SiliconFlow Free inference models (China)](CATALOG.md#siliconflow-free)
- <a id="perplexity-standard"></a>[Standard search](CATALOG.md#perplexity-standard)
- <a id="lenny-stripe"></a>[Stripe · Stripe Atlas](CATALOG.md#lenny-stripe) (paid subscription required) (paid discount)
- <a id="suno-referral"></a>[Suno referral rewards](CATALOG.md#suno-referral)
- <a id="lenny-supercut"></a>[Supercut · Pro](CATALOG.md#lenny-supercut) (paid subscription required)
- <a id="tavily"></a>[Tavily](CATALOG.md#tavily)
- <a id="tencent-tokenhub"></a>[Tencent Cloud TokenHub new-user trial](CATALOG.md#tencent-tokenhub)
- <a id="tencent-search"></a>[Tencent Yuanbao Search / WSA](CATALOG.md#tencent-search) (no confirmed free offer)
- <a id="lenny-textexpander"></a>[TextExpander · Pro](CATALOG.md#lenny-textexpander) (paid subscription required)
- <a id="tinyfetch"></a>[TinyFish TinyFetch](CATALOG.md#tinyfetch)
- <a id="tinysearch"></a>[TinyFish TinySearch](CATALOG.md#tinysearch)
- <a id="unsearch"></a>[UnSearch](CATALOG.md#unsearch)
- <a id="unifuncs"></a>[UniFuncs](CATALOG.md#unifuncs) (no confirmed free offer)
- <a id="upstage-startups"></a>[Upstage Startup Solar API credits](CATALOG.md#upstage-startups)
- <a id="vercel-ai-gateway"></a>[Vercel AI Gateway](CATALOG.md#vercel-ai-gateway)
- <a id="vercel-nemotron-free"></a>[Vercel AI Gateway free Nemotron endpoint](CATALOG.md#vercel-nemotron-free)
- <a id="volcengine-ark"></a>[Volcengine Ark free inference](CATALOG.md#volcengine-ark)
- <a id="voyage-ai"></a>[Voyage AI retrieval models](CATALOG.md#voyage-ai)
- <a id="lenny-waking-up"></a>[Waking Up](CATALOG.md#lenny-waking-up) (paid subscription required)
- <a id="lenny-warp"></a>[Warp · Build](CATALOG.md#lenny-warp) (paid subscription required) (retired)
- <a id="webpeel"></a>[WebPeel](CATALOG.md#webpeel) (pending review)
- <a id="lenny-wispr-flow"></a>[Wispr Flow · Pro](CATALOG.md#lenny-wispr-flow) (paid subscription required)
- <a id="lenny-x"></a>[X · The X Subscription](CATALOG.md#lenny-x) (paid subscription required) (pending review)
- <a id="you-signup"></a>[You.com API signup credits](CATALOG.md#you-signup)
- <a id="you"></a>[You.com free MCP](CATALOG.md#you)
- <a id="youmind-referral"></a>[YouMind referral rewards](CATALOG.md#youmind-referral) (pending review)
- <a id="youtube"></a>[YouTube Data API v3](CATALOG.md#youtube)
- <a id="glm-flash"></a>[Zhipu GLM-4.7-Flash](CATALOG.md#glm-flash)
- <a id="zyte"></a>[Zyte API](CATALOG.md#zyte)
- <a id="fal"></a>[fal Startup Program](CATALOG.md#fal)
- <a id="lenny-n8n"></a>[n8n · Cloud Starter](CATALOG.md#lenny-n8n) (paid subscription required)
- <a id="xai-search"></a>[xAI Web Search](CATALOG.md#xai-search) (no confirmed free offer)

</details>

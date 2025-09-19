from firecrawl import FirecrawlApp

firecrawl = FirecrawlApp(api_key="fc-f6da8708f32e4ba1a925d5ff98413d0c")

response = firecrawl.scrape(
    url="https://www.pwc.com/gx/en/issues/analytics/assets/pwc-ai-analysis-sizing-the-prize-report.pdf",
    formats=["markdown"]
)

print(response)

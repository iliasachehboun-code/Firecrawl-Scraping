import streamlit as st
from firecrawl import FirecrawlApp
import requests
from bs4 import BeautifulSoup

FIRECRAWL_KEY = "fc-7cb47598f5144f49816a55e8ab1b819f"
AIRTABLE_API_KEY = "ton_api_key"
AIRTABLE_BASE_ID = "appdy8gyjm6dcXfvp"
AIRTABLE_TABLE_ID = "tblyU5DpVM8lxTaEY"

firecrawl = FirecrawlApp(api_key=FIRECRAWL_KEY)

st.set_page_config(page_title=" FireCrawl Dashboard", page_icon="🕷️", layout="wide")
st.title(" FireCrawl Scraper")
st.markdown("Visualise et envoie les données dans **Airtable** avec style !")

url = st.text_input(" URL à scraper :", "https://www.pwc.com/gx/en/issues/analytics/assets/pwc-ai-analysis-sizing-the-prize-report.pdf")

if st.button(" Lancer le scraping"):
    with st.spinner("Scraping en cours..."):
        try:
            result = firecrawl.scrape(url=url, formats=["markdown", "html"])
            soup = BeautifulSoup(result.html, "html.parser")
            plain_text = soup.get_text()

            listings = plain_text.split("Ref :")[1:]  
            st.success(f" {len(listings)} annonces trouvées !")

            for i, listing in enumerate(listings, start=1):
                st.markdown(f"### 🏠 Annonce {i}")
                st.write(listing[:500] + "..." if len(listing) > 500 else listing)

                if st.button(f"📤 Envoyer Annonce {i} vers Airtable", key=f"btn_{i}"):
                    record = {"fields": {"raw_text": listing}}
                    response = requests.post(
                        f"https://api.airtable.com/v0/{AIRTABLE_BASE_ID}/{AIRTABLE_TABLE_ID}",
                        headers={
                            "Authorization": f"Bearer {AIRTABLE_API_KEY}",
                            "Content-Type": "application/json"
                        },
                        json=record
                    )
                    if response.status_code == 200:
                        st.success(f" Annonce {i} envoyée dans Airtable !")
                    else:
                        st.error(" Erreur lors de l'envoi")

        except Exception as e:
            st.error(f"Erreur : {e}")

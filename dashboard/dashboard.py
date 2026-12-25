import os
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()
API_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:8000").rstrip("/")

st.set_page_config(page_title="SEO Automation Agent", page_icon="🔎", layout="wide")
st.title("🔎 Off-Page SEO Automation Agent")
st.caption("Phase 1 · Client workspace management")

def api_request(method, path, **kwargs):
    try:
        response = requests.request(method, f"{API_URL}{path}", timeout=10, **kwargs)
        response.raise_for_status()
        return response
    except requests.RequestException as exc:
        st.error(f"API connection error: {exc}")
        return None

def csv_lines(value: str) -> list[str]:
    return [x.strip() for x in value.splitlines() if x.strip()]

health = api_request("GET", "/health")
if health is None:
    st.warning("Start the FastAPI server in another terminal, then refresh this page.")
    st.stop()

clients_response = api_request("GET", "/clients")
clients = clients_response.json() if clients_response else []

c1, c2, c3 = st.columns(3)
c1.metric("Total Clients", len(clients))
c2.metric("Client Workspaces", len(clients))
c3.metric("API Status", "Connected")

tab1, tab2 = st.tabs(["➕ Add Client", "📋 Manage Clients"])

with tab1:
    with st.form("add_client_form", clear_on_submit=True):
        st.subheader("Create a client workspace")
        col1, col2 = st.columns(2)
        client_name = col1.text_input("Client Name *")
        company_name = col2.text_input("Company Name")
        website_url = col1.text_input("Website URL *", placeholder="https://example.com")
        business_niche = col2.text_input("Business Niche *", placeholder="e.g. Dental clinic")
        business_description = st.text_area("Business Description")
        col3, col4 = st.columns(2)
        target_country = col3.text_input("Target Country")
        target_city = col4.text_input("Target City")
        target_keywords = st.text_area("Target Keywords (one per line)")
        col5, col6 = st.columns(2)
        primary_keywords = col5.text_area("Primary Keywords (one per line)")
        secondary_keywords = col6.text_area("Secondary Keywords (one per line)")
        target_landing_pages = st.text_area("Target Landing Pages (one URL per line)")
        preferred_anchor_text = st.text_area("Preferred Anchor Text (one per line)")
        competitor_websites = st.text_area("Competitor Websites (one URL per line)")
        brand_guidelines = st.text_area("Brand Guidelines")
        contact_information = st.text_area("Contact Information")
        submitted = st.form_submit_button("Save Client", type="primary")

        if submitted:
            if not client_name.strip() or not website_url.strip() or not business_niche.strip():
                st.error("Client Name, Website URL and Business Niche are required.")
            else:
                payload = {
                    "client_name": client_name.strip(),
                    "company_name": company_name.strip() or None,
                    "website_url": website_url.strip(),
                    "business_niche": business_niche.strip(),
                    "business_description": business_description or None,
                    "target_country": target_country or None,
                    "target_city": target_city or None,
                    "target_keywords": csv_lines(target_keywords),
                    "primary_keywords": csv_lines(primary_keywords),
                    "secondary_keywords": csv_lines(secondary_keywords),
                    "target_landing_pages": csv_lines(target_landing_pages),
                    "preferred_anchor_text": csv_lines(preferred_anchor_text),
                    "competitor_websites": csv_lines(competitor_websites),
                    "brand_guidelines": brand_guidelines or None,
                    "contact_information": contact_information or None,
                }
                response = api_request("POST", "/clients", json=payload)
                if response:
                    st.success(f"Client created successfully. Client ID: {response.json()['id']}")
                    st.rerun()

with tab2:
    st.subheader("Client workspaces")
    if not clients:
        st.info("No clients added yet. Use the Add Client tab to create the first workspace.")
    else:
        for client in clients:
            with st.expander(f"#{client['id']} · {client['client_name']} — {client['website_url']}"):
                st.write(f"**Niche:** {client['business_niche']}")
                st.write(f"**Company:** {client.get('company_name') or '—'}")
                st.write(f"**Target:** {', '.join(filter(None, [client.get('target_city'), client.get('target_country')])) or '—'}")
                st.write("**Target keywords:** " + (", ".join(client.get("target_keywords", [])) or "—"))
                st.write("**Primary keywords:** " + (", ".join(client.get("primary_keywords", [])) or "—"))
                with st.form(f"edit_{client['id']}"):
                    st.markdown("**Edit basic details**")
                    new_name = st.text_input("Client Name", value=client["client_name"], key=f"name_{client['id']}")
                    new_company = st.text_input("Company Name", value=client.get("company_name") or "", key=f"company_{client['id']}")
                    new_url = st.text_input("Website URL", value=client["website_url"], key=f"url_{client['id']}")
                    new_niche = st.text_input("Business Niche", value=client["business_niche"], key=f"niche_{client['id']}")
                    save = st.form_submit_button("Update Client")
                    if save:
                        result = api_request("PUT", f"/clients/{client['id']}", json={
                            "client_name": new_name, "company_name": new_company or None,
                            "website_url": new_url, "business_niche": new_niche
                        })
                        if result:
                            st.success("Client updated.")
                            st.rerun()
                confirm = st.checkbox("I confirm I want to delete this client", key=f"confirm_{client['id']}")
                if st.button("Delete Client", key=f"delete_{client['id']}", disabled=not confirm):
                    result = api_request("DELETE", f"/clients/{client['id']}")
                    if result is not None:
                        st.success("Client deleted.")
                        st.rerun()

st.divider()
st.caption("Local development MVP. Do not expose this dashboard publicly until authentication and authorization are implemented.")

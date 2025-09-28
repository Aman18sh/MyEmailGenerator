import streamlit as st
from langchain_community.document_loaders import WebBaseLoader

from main import MailGenerator
from utils import clean_text


def create_streamlit_app(llm, clean_text):
    # Page setup
    st.set_page_config(
        layout="wide",
        page_title="MyColdEmailGenerator",
        page_icon="📧"
    )

    # Title
    st.markdown(
        """
        <h1 style='text-align: center; color: #4CAF50;'>
            📧 My Personalized Cold Email Generator
        </h1>
        <p style='text-align: center; font-size:18px; color: gray;'>
            Generate professional cold emails from job postings in seconds 🚀
        </p>
        """,
        unsafe_allow_html=True
    )

    # Sidebar for links
    st.sidebar.header("🔗 My Links")
    st.sidebar.markdown("[🌐 Portfolio](https://aman18sh.github.io/portfolio/)")
    st.sidebar.markdown("[🔗 LinkedIn](https://www.linkedin.com/in/aman-sharma-4272ab231)")
    st.sidebar.markdown("[✍️ Medium](https://medium.com/@amansharmaaa9313)")
    st.sidebar.markdown("[💻 GitHub](https://github.com/Aman18sh)")

    # URL input section
    st.subheader("🔍 Enter Career Page URL")
    url_input = st.text_input("Paste a job listing URL:", value="https://jobs.infoedge.com/job")
    submit_button = st.button("✨ Generate Email")

    # Links dictionary
    links = {
        "portfolio": "https://aman18sh.github.io/portfolio/",
        "linkedin": "https://www.linkedin.com/in/aman-sharma-4272ab231",
        "medium": "https://medium.com/@amansharmaaa9313",
        "github": "https://github.com/Aman18sh"
    }

    # Email generation
    if submit_button:
        with st.spinner("🔄 Scraping job description and generating email..."):
            try:
                loader = WebBaseLoader([url_input])
                data = clean_text(loader.load().pop().page_content)
                jobs = llm.extract_jobs(data)

                st.success(f"✅ Found {len(jobs)} job posting(s). Generating email...")

                email = llm.write_mail(jobs, links)

                st.subheader("📨 Your Personalized Email")
                st.code(email, language='markdown')

            except Exception as e:
                st.error(f"❌ Oops! An error occurred: {e}")


if __name__ == "__main__":
    mailgen = MailGenerator()
    create_streamlit_app(mailgen, clean_text)

import os
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exceptions import OutputParserException
from dotenv import load_dotenv

load_dotenv()


class MailGenerator:
    def __init__(self):
        self.llm = ChatGroq(
            temperature=0,
            groq_api_key = os.getenv("GROQ_API_KEY"),
            model_name ='llama-3.3-70b-versatile'
            )

    def extract_jobs(self,cleaned_text):
        prompt_extract = PromptTemplate.from_template(
            """
            ### SCRAPED TEXT FROM WEBSITE:
            {page_data}
            ### INSTRUCTION:
            The scraped text is from the career's page of a website.
            Your job is to extract the job postings and return them in JSON format containing the following keys: `role`, `experience`, `skills` and `description`.
            Only return the valid JSON.
            ### VALID JSON (NO PREAMBLE):
            """
        )
        chain_extract = prompt_extract | self.llm
        res = chain_extract.invoke(input={"page_data": cleaned_text})

        try:
            json_parser = JsonOutputParser()
            parsed = json_parser.parse(res.content)
        except OutputParserException:
            raise OutputParserException("Context too big. Unable to parse jobs.")
        return parsed if isinstance(res, list) else [parsed]

    def write_mail(self, job, links):
        prompt_email = PromptTemplate.from_template(
            """
            ### JOB DESCRIPTION:
            {job_description}

            ### INSTRUCTION:
            You are Aman Sharma:
            - Data Science Enthusiast | Aspiring Data Scientist
            - Master’s student in Data Analytics at Digital University Kerala (formerly IIITM-K)
            - Graduate in Data Analytics from Delhi Skill and Entrepreneurship University
            - Passionate about solving real-world problems with data and exploring emerging technologies like Generative AI and Agentic AI
            - Strong foundation in analytics and visualization, continuously expanding expertise

            Generate a professional cold email that:
            - Shows enthusiasm for the role
            - Highlights alignment of your skills with the job
            - Mentions your academic background
            - Ends with a polite request to connect
            - Add a signature block with your personal bio + Portfolio, LinkedIn, Medium, and GitHub links.

            ### LINKS:
            🌐 Portfolio: {portfolio}  
            🔗 LinkedIn: {linkedin}  
            ✍️ Medium: {medium}  
            💻 GitHub: {github} 

            ### EMAIL (NO PREAMBLE):
            """
    )
        

        chain_email = prompt_email | self.llm
        res = chain_email.invoke({
            "job_description": str(job),
            "portfolio": links.get("portfolio", ""),
            "linkedin": links.get("linkedin", ""),
            "medium": links.get("medium", ""),
            "github": links.get("github", "")
        })
        return res.content


if __name__ == "__main__":
    mg = MailGenerator()

    # Example scraped job text
    scraped_text = "We are hiring an Associate Analyst at Mastercard Bangkok..."
    
    # Extract jobs
    jobs = mg.extract_jobs(scraped_text)

    # Social links
    links = {
        "portfolio": "https://aman18sh.github.io/portfolio/",
        "linkedin": "https://www.linkedin.com/in/aman-sharma-4272ab231",
        "medium": "https://medium.com/@amansharmaaa9313",
        "github": "https://github.com/Aman18sh"
    }

    # Generate email for first job
    email = mg.write_mail(jobs[0], links)
    print(email)
















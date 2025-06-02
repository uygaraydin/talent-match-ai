import os
from dotenv import load_dotenv
import requests
load_dotenv()

def scrap_linkedin_job(linkedin_job_url: str):
    """
    Scrape information from LinkedIn jobs,
    Manually scrape the information from the LinkedIn jobs
    """

    api_endpoint="https://api.scrapin.io/enrichment/jobs/details"

    querystring = {"apikey":os.getenv("SCRAPIN_API_KEY"),
                   "url":linkedin_job_url}

    response = requests.get(api_endpoint,
                            params=querystring)

    
    keys = ["title", "companyName", "description", "experienceLevel"]

    data = response.json().get("job", {})

    filtered_data = {k: v for k, v in data.items() if k in keys and v not in (None, "", [])}


    return filtered_data




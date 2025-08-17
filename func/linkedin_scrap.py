import os
from dotenv import load_dotenv
import requests
load_dotenv()

def scrap_linkedin_job(linkedin_job_url: str):
   """
   Gets job information from LinkedIn using API.
   Returns job title, company, description and experience level.
   """

   # API endpoint for job scraping service
   api_endpoint = "https://api.scrapin.io/enrichment/jobs/details"

   # Parameters for API request
   querystring = {
       "apikey": os.getenv("SCRAPIN_API_KEY"),  # API key from .env file
       "url": linkedin_job_url                   # LinkedIn job URL
   }

   # Make API request to get job data
   response = requests.get(api_endpoint, params=querystring)

   # Only keep these important job fields
   keys = ["title", "companyName", "description", "experienceLevel"]

   # Get job data from API response
   data = response.json().get("job", {})

   # Filter data: only keep wanted fields with actual values
   filtered_data = {k: v for k, v in data.items() if k in keys and v not in (None, "", [])}

   return filtered_data
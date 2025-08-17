from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from func.cv_loader import cv_loader
from func.linkedin_scrap import scrap_linkedin_job
from models.output_parser import cv_evaluation_parser, CVEvaluation

load_dotenv()

def evaluate_cv_against_job(cv_path: str, job_url: str) -> CVEvaluation:
   """
   Compares a CV with a job posting using AI.
   Returns evaluation with score, strengths, weaknesses and summary.
   """
   
   # Load CV text from PDF file
   cv_text = cv_loader(cv_path)
   
   # Get job details from LinkedIn URL
   job_text = scrap_linkedin_job(job_url)

   # Initialize OpenAI model
   llm = ChatOpenAI(model="gpt-4o")

   # Prompt template for AI evaluation
   template = """
   Sen deneyimli bir işe alım uzmanı gibi davranıyorsun. Aşağıda bir iş ilanı ve bir adayın CV'si yer alıyor.

   Görevin:
   - Adayın bu pozisyona ne kadar uygun olduğunu analiz et ve bir uyum puanı ver (10 üzerinden, sayısal).
   - Hangi alanlarda güçlü olduğunu belirt.
   - Eksik veya yetersiz olduğu noktaları açıkla.
   - Son olarak bir özet ver.
   
   İş İlanı:
   {job_text}

   Adayın CV'si:
   {cv_text}
   
   Yanıtını şu formatta ver:
   {format_instructions}

   Lütfen değerlendirmeni detaylı ve profesyonel şekilde yap. Tüm cümleler Türkçe olsun.
   """

   # Create prompt template with variables
   prompt_template = PromptTemplate(
       template=template,
       input_variables=["job_text", "cv_text"],  # Data inputs
       partial_variables={"format_instructions": cv_evaluation_parser.get_format_instructions()}  # Output format
   )

   # Create LangChain pipeline: prompt → AI → parser
   chain = prompt_template | llm | cv_evaluation_parser

   # Run the evaluation with actual data
   response: CVEvaluation = chain.invoke({
       "job_text": job_text,
       "cv_text": cv_text
   })

   return response


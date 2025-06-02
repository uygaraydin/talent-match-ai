from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from func.cv import cv_loader
from func.linkedin import scrap_linkedin_job
from models.output_parser import cv_evaluation_parser, CVEvaluation


load_dotenv()

def evaluate_cv_against_job(cv_path: str, job_url: str) -> CVEvaluation:
    cv_text = cv_loader(cv_path)
    job_text = scrap_linkedin_job(job_url)

    llm = ChatOpenAI(model="gpt-4o")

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

    prompt_template = PromptTemplate(
        template=template,
        input_variables=["job_text", "cv_text"],
        partial_variables={"format_instructions": cv_evaluation_parser.get_format_instructions()}
    )

    chain = prompt_template | llm | cv_evaluation_parser

    response: CVEvaluation = chain.invoke({
        "job_text": job_text,
        "cv_text": cv_text
    })

    return response



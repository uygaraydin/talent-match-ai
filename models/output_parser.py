from typing import List, Dict, Any
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

class CVEvaluation(BaseModel):
   """
   This model holds CV evaluation results.
   It converts AI text output into structured data.
   """
   
   # Score from 0 to 10 for job fit
   fit_skor: int = Field(description="0'dan 10'a kadar genel uyum puanı")
   
   # List of candidate's strong points
   guclu_yonler: List[str] = Field(description="CV'deki güçlü yönler")
   
   # List of candidate's weak points or missing skills
   zayif_yonler: List[str] = Field(description="CV'nin zayıf, eksik kaldığı alanlar")
   
   # AI's general evaluation text
   ozet: str = Field(description="Genel değerlendirme özeti")

   def to_dict(self) -> Dict[str, Any]:
       """
       Converts model data to dictionary format.
       Used for reports and data export.
       """
       return {
           "Uygunluk Skoru": self.fit_skor,
           "Güçlü Yönler": self.guclu_yonler,
           "Zayıf Yönler": self.zayif_yonler,
           "Özet": self.ozet
       }

# Parser that converts AI output to CVEvaluation model
# Tells AI how to format the response in the prompt
cv_evaluation_parser = PydanticOutputParser(pydantic_object=CVEvaluation)
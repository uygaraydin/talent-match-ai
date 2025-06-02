from typing import List, Dict, Any
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

class CVEvaluation(BaseModel):
    fit_skor: int = Field(description="0'dan 10'a kadar genel uyum puanı")
    guclu_yonler: List[str] = Field(description="CV'deki güçlü yönler")
    zayif_yonler: List[str] = Field(description="CV'nin zayıf, eksik kaldığı alanlar")
    ozet: str = Field(description="Genel değerlendirme özeti")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "Uygunluk Skoru": self.fit_skor,
            "Güçlü Yönler": self.guclu_yonler,
            "Zayıf Yönler": self.zayif_yonler,
            "Özet": self.ozet
        }

cv_evaluation_parser = PydanticOutputParser(pydantic_object=CVEvaluation)

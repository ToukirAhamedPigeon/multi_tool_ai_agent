from db_tools import DBTool
from web_tool import MedicalWebSearchTool

DATA_KEYWORDS = ["count","average","mean","top","rows","examples"]
WEB_KEYWORDS = ["definition","symptom","cure","treatment","causes"]

def is_data_question(q: str) -> bool:
    ql = q.lower()
    if any(k in ql for k in DATA_KEYWORDS):
        return True
    if any(d in ql for d in ["heart","cancer","diabetes"]) and not any(w in ql for w in WEB_KEYWORDS):
        return True
    return False

def choose_dataset(q: str):
    ql = q.lower()
    if "heart" in ql: return "heart"
    if "cancer" in ql: return "cancer"
    if "diabetes" in ql: return "diabetes"
    return None

class MainAgent:
    def __init__(self, heart_db=None, cancer_db=None, diabetes_db=None, web_tool=None):
        self.heart_tool = DBTool(heart_db, "heart_disease") if heart_db else None
        self.cancer_tool = DBTool(cancer_db, "cancer") if cancer_db else None
        self.diabetes_tool = DBTool(diabetes_db, "diabetes") if diabetes_db else None
        self.web_tool = web_tool or MedicalWebSearchTool()

    def answer(self, question: str):
        if is_data_question(question):
            dataset = choose_dataset(question)
            ql = question.lower()
            if "how many" in ql or "count" in ql:
                if dataset=="heart" and self.heart_tool: return self.heart_tool.count_where().to_dict()
                if dataset=="cancer" and self.cancer_tool: return self.cancer_tool.count_where().to_dict()
                if dataset=="diabetes" and self.diabetes_tool: return self.diabetes_tool.count_where().to_dict()
            if "average" in ql or "mean" in ql:
                col = "age"
                if dataset=="heart" and self.heart_tool: return self.heart_tool.average(col).to_dict()
                if dataset=="diabetes" and self.diabetes_tool: return self.diabetes_tool.average(col).to_dict()
            return {"error":"Pattern not implemented"}
        else:
            return self.web_tool.run(question)

    def close(self):
        if self.heart_tool: self.heart_tool.close()
        if self.cancer_tool: self.cancer_tool.close()
        if self.diabetes_tool: self.diabetes_tool.close()

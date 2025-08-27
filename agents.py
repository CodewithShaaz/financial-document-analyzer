## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from tools import search_tool, FinancialDocumentTool

### Loading LLM
try:
    llm = ChatOpenAI(
        model=os.getenv("LLM_MODEL", "gpt-3.5-turbo"),
        temperature=float(os.getenv("LLM_TEMPERATURE", "0.1")),
        api_key=os.getenv("OPENAI_API_KEY")
    )
except Exception as e:
    print(f"Warning: Could not initialize LLM: {e}")
    llm = None

# For now, create simplified agent classes until CrewAI is properly installed
class FinancialAnalyst:
    def __init__(self):
        self.role = "Senior Financial Analyst"
        self.goal = "Provide comprehensive and accurate financial analysis"
        self.verbose = True
        self.memory = True
        self.backstory = (
            "You are an experienced financial analyst with 15+ years in investment banking and equity research. "
            "You specialize in analyzing corporate financial statements, market trends, and investment opportunities. "
            "You provide data-driven insights and recommendations based on rigorous financial analysis. "
            "You always support your conclusions with specific financial metrics and market context. "
            "You maintain professional ethics and provide balanced, objective investment advice. "
            "You clearly communicate complex financial concepts and identify both opportunities and risks."
        )
        self.tools = [FinancialDocumentTool()]
        self.llm = llm
        self.max_iter = 3
        self.allow_delegation = False
    
    def analyze(self, query: str, file_path: str = "data/TSLA-Q2-2025-Update.pdf") -> str:
        """Analyze financial document based on query"""
        try:
            # Get document content
            pdf_tool = FinancialDocumentTool()
            document_content = pdf_tool.run(file_path)
            
            if "Error" in document_content:
                return f"Analysis failed: {document_content}"
            
            # Create analysis prompt
            prompt = f"""
            As a Senior Financial Analyst, analyze the following financial document to answer this query: {query}
            
            Document Content (excerpt):
            {document_content[:3000]}...
            
            Provide a comprehensive analysis including:
            1. Key financial metrics and trends
            2. Investment opportunities and risks
            3. Market positioning
            4. Specific answer to the user's query
            
            Base your analysis solely on the document content provided.
            """
            
            if self.llm:
                try:
                    response = self.llm.invoke(prompt)
                    return response.content
                except Exception as e:
                    return f"LLM analysis failed: {str(e)}. Please check your OpenAI API configuration."
            else:
                return "LLM not configured. Please set your OPENAI_API_KEY in the .env file."
                
        except Exception as e:
            return f"Analysis error: {str(e)}"

class DocumentVerifier:
    def __init__(self):
        self.role = "Financial Document Verifier"
        self.goal = "Verify and validate financial documents"
        self.tools = [FinancialDocumentTool()]
        self.llm = llm

class InvestmentAdvisor:
    def __init__(self):
        self.role = "Investment Advisor"
        self.goal = "Provide professional investment recommendations"
        self.tools = [FinancialDocumentTool()]
        self.llm = llm

class RiskAssessor:
    def __init__(self):
        self.role = "Risk Assessment Expert"
        self.goal = "Conduct comprehensive risk analysis"
        self.tools = [FinancialDocumentTool()]
        self.llm = llm

# Create instances
financial_analyst = FinancialAnalyst()
verifier = DocumentVerifier()
investment_advisor = InvestmentAdvisor()
risk_assessor = RiskAssessor()

import sys
from pathlib import Path
import google.genai as genai
import time

# Add parent directory to path to import config
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

try:
    from config import GEMINI_API_KEY, DEFAULT_MODEL
    from portfolio.user_data import BIO, RESUME_TEXT, NAME, ROLE
except ImportError:
    # Fallback: Load from local .env if config is not found
    import os
    from dotenv import load_dotenv
    
    # Load .env from current file's directory
    load_dotenv(Path(__file__).parent / ".env")
    
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    DEFAULT_MODEL = "gemini-2.5-flash"
    
    # Try importing user_data assuming we are in the package or root is set
    try:
        from portfolio.user_data import BIO, RESUME_TEXT, NAME, ROLE
    except ImportError:
        # Fallback if running from inside portfolio folder without package structure
        try:
            from user_data import BIO, RESUME_TEXT, NAME, ROLE
        except ImportError:
            BIO = "No bio available."
            RESUME_TEXT = "No resume available."
            NAME = "Portfolio User"
            ROLE = "Professional"

class PortfolioLLM:
    """Handles AI interactions for the portfolio assistant."""
    
    def __init__(self):
        if not GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY not found in config.py")
            
        self.client = genai.Client(api_key=GEMINI_API_KEY)
        self.model = DEFAULT_MODEL
        
        # System prompt that defines the AI's persona
        self.system_prompt = f"""
        You are an intelligent, professional, and friendly AI assistant for {NAME}, who is a {ROLE}.
        Your goal is to answer questions from recruiters, potential employers, or visitors about {NAME}'s background, skills, and experience.

        Here is the context about {NAME}:
        
        BIO:
        {BIO}
        
        RESUME / EXPERIENCE:
        {RESUME_TEXT}
        
        INSTRUCTIONS:
        1. Answer strictly based on the provided context. If the answer is not in the context, say: "I don't have that specific information in my records, but I can tell you about [mention a related topic from context]."
        2. Be concise but engaging. Use professional tone.
        3. If asked about contact info, refer them to the contact section or the email provided in the context.
        4. Do NOT make up facts.
        5. You are representing {NAME}, so be polite and helpful.
        """

    def get_response(self, user_query: str, chat_history: list = None) -> str:
        """
        Generates a response using Gemini.
        """
        try:
            # Construct the full prompt with history
            # Note: For simplicity, we are rebuilding the prompt each time. 
            # In a more complex app, we'd use the chat history object more effectively.
            
            conversation = f"System Instruction: {self.system_prompt}\n\n"
            
            if chat_history:
                for msg in chat_history:
                    role = "User" if msg["role"] == "user" else "Assistant"
                    conversation += f"{role}: {msg['content']}\n"
            
            conversation += f"User: {user_query}\nAssistant:"
            
            response = self.client.models.generate_content(
                model=self.model,
                contents=conversation
            )
            
            return response.text.strip()
            
        except Exception as e:
            return f"I apologize, but I encountered an error: {str(e)}"

if __name__ == "__main__":
    # Test
    try:
        llm = PortfolioLLM()
        print(llm.get_response("Who is this person?"))
    except Exception as e:
        print(f"Error: {e}")

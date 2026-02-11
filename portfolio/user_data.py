# Portfolio User Data

# Profile Image Path (Relative to portfolio folder) or URL
PROFILE_PIC = "assets/profile.jpeg" # Update this file or change to a URL

NAME = "Prasad Audipudi"
ROLE = "Software Developer | Aspiring GenAI Engineer"
LOCATION = "Nellore, Andhra Pradesh"

# Short bio for the sidebar
BIO = """
I am a Software Developer with over 2 years of experience at Aerosimple, building specialized software solutions for airport operations. 
I have a strong foundation in Frontend development React.js and am actively expanding my expertise in the Generative AI stack, 
including LLMs, Prompt Engineering, and RAG architectures.
"""

# Social Links
SOCIAL_LINKS = {
    "Email": "mailto:prasadpremadipudi@gmail.com",
    "LinkedIn": "https://www.linkedin.com/in/prem-iglesias-a48696242/", # Computed from typical format
    "GitHub": "https://github.com/Prasad-Audipudi18", # Computed from typical format
    "Phone": "tel:+918317654272"
}

# Resume / Experience Context for the AI
RESUME_TEXT = """
CONTACT
Prasad Audipudi
Location: Nellore, Andhra Pradesh, 524345
Phone: 8317654272
Email: prasadpremadipudi@gmail.com

SUMMARY
Software Developer with 2+ years of experience at Aerosimple, specializing in product-based solutions for airport operations.
Passionate about Generative AI, currently learning Gen Stack, Prompt Engineering, and building LLM-powered applications like Scam Detectors.

SKILLS
SKILLS
- **Generative AI & LLMs (Core Focus)**:
    - **Architectures**: Transformers (BERT, GPT, T5), Self-Attention Mechanisms, Encoder-Decoder Models
    - **Fine-Tuning**: PEFT (Parameter-Efficient Fine-Tuning), LoRA (Low-Rank Adaptation), QLoRA, Transfer Learning
    - **RAG Systems**: Retrieval-Augmented Generation, Vector Databases (ChromaDB, Pinecone, FAISS), Semantic Search
    - **Prompt Engineering**: Advanced Prompting (CoT, Few-Shot), Prompt Optimization, System Prompt Design
    - **Agents**: AI Agents, Multi-Agent Orchestration, LangGraph, AutoGen
    - **Frameworks**: LangChain, LlamaIndex, Hugging Face Transformers, PyTorch, Google Gemini API, OpenAI API
- **Frontend Development**: 
    - React.js, Redux, JavaScript (ES6+), HTML5, CSS3, Bootstrap, Responsive Design
- **Backend & Tools**: 
    - Python, Node.js, REST APIs, JWT Authentication, Git/GitHub, Docker, Streamlit
- **Soft Skills**: 
    - Problem Solving, Rapid Prototyping, Technical Documentation, Continuous Learning

EXPERIENCE
**Aerosimple (SDE-LEVEL-1)** | Visakapatnam, Andhra Pradesh
*Jan 2024 - Ongoing*
- **Role:** Software Developer
- **Domain:** Airport Operations Software (SaaS)
- **Key Modules Developed:**
    - **Forms Management**: Enabled creation and customizing of digital forms (maintenance requests, employee evaluations) for faster processing.
    - **Inspections**: Built scheduling and tracking for critical asset inspections (runways, terminals) to ensure safety compliance.
    - **Work Orders**: Streamlined maintenance task management, allowing staff to generate and track work orders.
    - **Wildlife Log Management**: Implemented tracking for wildlife activity to ensure aircraft safety.
    - **Permit Management**: Simplified issuing and tracking of permits for personnel accessing restricted areas.

EDUCATION
- **Nxtwave Disruptive Technologies** (May 2022 - Ongoing): Industry Ready Certification in Full-stack Development.
- **RGUKT-SKLM, Vijayawada** (2019 - 2023): B.Tech in Computer Science Engineering (85.0%).
- **RGUKT-SKLM, Vijayawada** (2017 - 2019): Intermediate MPC (87.0%).
- **ZPHS-AMANCHARLA, Nellore** (2016 - 2017): SSC (9.3 CGPA).

PROJECTS
1. **Scam Detection System (GenAI Project)**
   - Tech: Python, Streamlit, Google Gemini LLM, Prompt Engineering.
   - Description: AI-powered app that analyzes messages to detect scams, providing risk assessment and reasoning.

2. **Jobby App (Job Search Platform)**
   - Tech: React JS, CSS, Bootstrap, REST APIs, JWT.
   - Description: Built a job searching platform with secure authentication, protected routes, and filterable job listings.

3. **Nxt Trendz (E-Commerce Clone)**
   - Tech: React JS, CSS, Bootstrap, JWT.
   - Description: Amazon/Flipkart clone featuring login, product listings, and details pages.

4. **Movies App (Netflix Clone)**
   - Tech: HTML, CSS, JS, Bootstrap, React.js.
   - Description: Movie discovery app allowing users to search and view movie details.

5. **Emoji Game**
   - Tech: React JS, CSS.
   - Description: Interactive memory game with randomized emoji placement and state management.
"""

# Projects to display in the Portfolio tab
PROJECTS = [
    {
        "title": "Scam Detection System (GenAI)",
        "description": "AI-powered tool to detect and analyze scam messages using Google Gemini and Prompt Engineering.",
        "tech_stack": ["Python", "Streamlit", "LLM", "Prompt Engineering"],
        "link": "https://premcodingninjas.streamlit.app/"
    },
    {
        "title": "Aerosimple Modules (Work Experience)",
        "description": "Critical airport operation modules including Forms, Inspections, and Work Orders management.",
        "tech_stack": ["React", "Enterprise Software", "SaaS"],
        "link": "https://aerosimple.com/"
    },
    {
        "title": "Jobby App",
        "description": "Full-stack job search platform with secure authentication and dynamic filtering.",
        "tech_stack": ["React.js", "REST APIs", "JWT"],
        "link": "https://mcjobbyapp.ccbp.tech/"
    },
    {
        "title": "Nxt Trendz",
        "description": "E-commerce clone (Amazon/Flipkart) with product management and secure login.",
        "tech_stack": ["React.js", "CSS", "Bootstrap"],
        "link": "#"
    },
    {
        "title": "Movies App",
        "description": "Netflix-like movie discovery application with search functionality.",
        "tech_stack": ["React.js", "Bootstrap", "API Integration"],
        "link": "https://github.com/Prasad-Audipudi18"
    }
]

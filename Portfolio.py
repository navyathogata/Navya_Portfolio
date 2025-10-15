import streamlit as st
from PIL import Image

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Navya Thogata | AI Product manager Portfolio", page_icon="💡", layout="wide")

# ---------------- HEADER ----------------
col1, col2 = st.columns([1,3])
with col1:
    image = Image.open("Profile.jpg")  # Add your profile photo
    st.image(image, width=200)
with col2:
    st.title("Navya Thogata")
    st.subheader("AI Product Manager | Project Lead | Data Scientist | Freelancer")
    st.write("I’m an innovative and results-driven AI Product Manager, Project Lead, and Data Scientist with a strong background in machine learning, data analytics, and product lifecycle management. I specialize in building and managing intelligent systems that merge technical excellence with strategic vision.With 3+ years of experience across analytics, AI engineering, and cross-functional project delivery, I’ve led initiatives that turn complex data and research into scalable, high-impact solutions. My expertise spans end-to-end AI product development — from research and model design to stakeholder alignment, deployment, and post-launch optimization.As a freelancer and consultant, I collaborate with startups, researchers, and product teams to design data-driven, human-centered AI applications that drive measurable results. My approach blends technical depth with leadership, ensuring every solution is not only functional but also user-focused and sustainable.")
st.divider()

# ---------------- ABOUT ----------------
st.header(" About Me")
st.write("""
I'm a results-driven **AI Product Manager and Project Lead** with experience in analytics, data engineering, and machine learning.  
I design and manage intelligent systems from idea to deployment — combining data, technology, and strategy.  

As a **freelancer**, I collaborate with startups and research teams to build AI-powered solutions that solve real-world challenges.
""")

st.divider()

# ---------------- ROLES & ACHIEVEMENTS ----------------
st.header(" Roles & Highlights")

col1, col2 = st.columns(2)

with col1:
    st.subheader(" AI Product Manager")
    st.write("""
    - Defined PRDs for generative AI tools and ML features.  
    - Collaborated with R&D and engineering teams for product delivery.  
    - Managed lifecycle of AI-based applications like **GenAIMI (Generative Motivational Interviewing App)**.
    """)

    st.subheader(" Data Scientist")
    st.write("""
    - Built predictive models and deep learning systems.  
    - Specialized in **CNNs, GANs, U-Net, Transformers**, and **LLMs**.  
    - Worked on projects like **Facial Movement Detection** and **Camouflaged Object Detection**.
    """)

with col2:
    st.subheader(" Project Lead")
    st.write("""
    - Led cross-functional AI teams to deliver data-driven solutions.  
    - Managed agile sprints, requirement analysis, and stakeholder communication.  
    - Focused on end-to-end project delivery and measurable impact.
    """)

    st.subheader(" Freelancer")
    st.write("""
    - Provide AI consulting and prototype development.  
    - Delivered POCs and automation tools for remote clients.  
    - Expertise in AI integration, dashboards, and analytics.
    """)

st.divider()

# ---------------- PROJECTS ----------------
st.header(" Featured Projects")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Facial Movement Panel (AI Verification System)")
    st.write("""
    🔹 Detects smiles, blinks, and head turns using **DECA** and **GANimation**.  
    🔹 Integrated with **Tkinter GUI** for identity verification.  
    🔹 **Tech:** Python, OpenCV, Deep Learning, Tkinter  
    """)
    st.link_button("GitHub Project", "https://github.com/navyathogata?tab=repositories")

    st.subheader("Generative AI Interview Assistant (GenAIMI)")
    st.write("""
    🔹 Designed a generative AI app for **motivational interviewing** using LLMs.  
    🔹 Responsible for project roadmap, user flow, and model integration.  
    🔹 **Tech:** Python, OpenAI API, NLP, Streamlit  
    """)
    st.link_button("GitHub Project", "https://github.com/navyathogata")

with col2:
    st.subheader("Camouflaged Object Detection (U-Net CNN)")
    st.write("""
    🔹 U-Net model to detect camouflaged objects from CHAMELEON & COCO datasets.  
    🔹 Achieved accuracy improvement via advanced augmentation and loss optimization.  
    🔹 **Tech:** TensorFlow, NumPy, OpenCV  
    """)
    st.link_button(" GitHub Project", "https://github.com/navyathogata")

    st.subheader("Smart Scheduling Solver")
    st.write("""
    🔹 AI-powered scheduler handling time constraints, activity types & commute limits.  
    🔹 Implemented using optimization and reinforcement learning principles.  
    🔹 **Tech:** Python, Pandas, Optimization Algorithms  
    """)
    st.link_button(" GitHub Project", "https://github.com/navyathogata")

st.divider()

# ---------------- SKILLS ----------------
st.header(" Skills & Tools")
st.write("""
**Programming:** Python, SQL, C++  
**AI/ML:** CNNs, GANs, Transformers, LLMs, NLP, TensorFlow, PyTorch  
**Data Tools:** Power BI, Tableau, Pandas, NumPy  
**Cloud & DevOps:** Azure ML, Git, Streamlit, FastAPI  
**Product Management:** PRD writing, Agile, Scrum, Stakeholder Management  
**Other:** Communication, Research, Leadership
""")

st.divider()

# ---------------- EDUCATION ----------------
st.header(" Education & Certifications")
st.write("""
**🎓 B.Tech – BEST Innovation University**  
Project: Neural Style Transfer using Deep Learning and TensorFlow  

**🏅 Certifications:**  
-  AI Product manager professional
- Agile & Screum approaches        
- Azure AI Fundamentals (AI-900)  
- Project Management professional Microsoft
- Azure AI Engineer- Microsoft 
""")

st.divider()

# ---------------- CONTACT ----------------
st.header("https://www.instagram.com/navya_koppala/")
st.write("""
**Email:** navya072112@gmail.com  
**LinkedIn:** [linkedin.com/in/yourlinkedin](https://www.linkedin.com/in/navyathogata/)  
**GitHub:** [github.com/yourusername](https://github.com/navyathogata)

""")

st.success(" Portfolio Ready! Run with: `streamlit run portfolio.py`")

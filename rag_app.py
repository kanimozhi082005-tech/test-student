import streamlit as st
import difflib

# --- Core RAG Logic (Copied from rag_sim.py) ---

class KnowledgeBase:
    def __init__(self):
        self.documents = [
            "Photosynthesis is the process used by plants, algae and certain bacteria to harness energy from sunlight and turn it into chemical energy.",
            "The two stages of photosynthesis are: the light-dependent reactions and the Calvin cycle.",
            "In the light-dependent reactions, chlorophyll absorbs energy from sunlight and then converts it into chemical energy with the use of water.",
            "The Calvin cycle uses the energy from short-lived electronically excited carriers to convert carbon dioxide and water into organic compounds.",
            "Mitochondria are the powerhouse of the cell, generating most of the chemical energy needed to power the cell's biochemical reactions."
        ]

    def get_all_docs(self):
        return self.documents

class Retriever:
    def __init__(self, knowledge_base):
        self.kb = knowledge_base

    def retrieve(self, query, top_k=2):
        docs = self.kb.get_all_docs()
        scored_docs = []
        for doc in docs:
            score = difflib.SequenceMatcher(None, query.lower(), doc.lower()).ratio()
            scored_docs.append((score, doc))
        
        scored_docs.sort(key=lambda x: x[0], reverse=True)
        top_results = [doc for score, doc in scored_docs[:top_k]]
        return top_results

class Generator:
    def evaluate(self, question, student_answer, context):
        context_text = " ".join(context)
        
        # MOCK Logic
        keywords = ["light-dependent", "calvin cycle", "sunlight", "energy"]
        matches = [kw for kw in keywords if kw in student_answer.lower()]
        
        if len(matches) >= 2:
            grade = "A"
            feedback = "Excellent. You correctly identified the key stages found in the material."
        elif len(matches) > 0:
            grade = "C"
            feedback = "Partially correct. You mentioned some relevant terms, but missed details on specific stages."
        else:
            grade = "F"
            feedback = "Incorrect. Your answer does not align with the provided material about photosynthesis."

        return {
            "grade": grade,
            "feedback": feedback,
            "evidence_used": context
        }

# --- Streamlit UI ---

def main():
    st.set_page_config(page_title="RAG Grader", page_icon="🎓")
    
    st.title("🎓 AI Student Answer Grader")
    st.markdown("A conceptual **RAG (Retrieval-Augmented Generation)** system playground.")
    
    # Initialize System
    if 'kb' not in st.session_state:
        st.session_state.kb = KnowledgeBase()
        st.session_state.retriever = Retriever(st.session_state.kb)
        st.session_state.generator = Generator()

    # Sidebar: Knowledge Base Preview
    with st.sidebar:
        st.header("📚 Knowledge Base")
        st.caption("The system 'knows' these facts:")
        for i, doc in enumerate(st.session_state.kb.documents):
            st.info(f"**Doc {i+1}:** {doc}")

    # Main Input Area
    st.subheader("📝 Simulation")
    
    default_q = "Explain the stages of photosynthesis."
    question = st.text_input("Exam Question", value=default_q)
    
    student_answer = st.text_area("Student's Answer", height=150, placeholder="Type the student's answer here...")

    if st.button("Evaluate Answer", type="primary"):
        if not student_answer:
            st.warning("Please enter an answer to grade.")
        else:
            with st.spinner("Retrieving relevant context and grading..."):
                # 1. Retrieve
                query = question + " " + student_answer
                retrieved_docs = st.session_state.retriever.retrieve(query)
                
                # 2. Generate
                result = st.session_state.generator.evaluate(question, student_answer, retrieved_docs)
            
            # 3. Display Results
            st.divider()
            
            col1, col2 = st.columns([1, 1])
            
            with col1:
                st.subheader("🔍 Retrieved Context")
                st.markdown("*The system looked at these chunks to verify facts:*")
                for doc in retrieved_docs:
                    st.success(f"📄 {doc}")
            
            with col2:
                st.subheader("🤖 Evaluation")
                
                grade_color = "green" if result['grade'] == 'A' else "orange" if result['grade'] == 'C' else "red"
                st.markdown(f"**Grade:** :{grade_color}[{result['grade']}]")
                st.markdown(f"**Feedback:** {result['feedback']}")

if __name__ == "__main__":
    main()

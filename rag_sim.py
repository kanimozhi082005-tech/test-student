import difflib

class KnowledgeBase:
    def __init__(self):
        # Simulating our vector database with some raw text chunks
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
        print(f"\n[Retriever] Searching for context relevant to: '{query}'...")
        # Simulating vector similarity using simple string similarity (SequenceMatcher)
        docs = self.kb.get_all_docs()
        scored_docs = []
        for doc in docs:
            # Simple ratio of similarity
            score = difflib.SequenceMatcher(None, query.lower(), doc.lower()).ratio()
            scored_docs.append((score, doc))
        
        # Sort by score descending
        scored_docs.sort(key=lambda x: x[0], reverse=True)
        
        # Select top k
        top_results = [doc for score, doc in scored_docs[:top_k]]
        
        for i, res in enumerate(top_results):
            print(f"[Retriever] Found (Rank {i+1}): ...{res[:60]}...")
            
        return top_results

class Generator:
    def evaluate(self, question, student_answer, context):
        print(f"\n[Generator] Received Context: {len(context)} chunks")
        print("[Generator] Analyzing Student Answer against Reasoning...")
        
        # This is a MOCK generation logic. 
        # In a real system, this prompt would go to an LLM like Gemini or GPT.
        
        context_text = " ".join(context)
        
        # Rudimentary keyword check to simulate "grading"
        keywords = ["light-dependent", "calvin cycle", "sunlight", "energy"]
        matches = [kw for kw in keywords if kw in student_answer.lower()]
        
        print("[Generator] Constructing Feedback...")
        
        if len(matches) >= 2:
            grade = "A"
            feedback = "Excellent. You correctly identified the key stages found in the material."
        elif len(matches) > 0:
            grade = "C"
            feedback = "Partially correct. You mentioned some relevant terms, but missed details on specific stages available in the context."
        else:
            grade = "F"
            feedback = "Incorrect. Your answer does not align with the provided material about photosynthesis."

        return {
            "grade": grade,
            "feedback": feedback,
            "evidence_used": context
        }

def main():
    # Setup
    kb = KnowledgeBase()
    retriever = Retriever(kb)
    generator = Generator()

    # Scenario
    question = "Explain the stages of photosynthesis."
    
    # strong answer
    student_answer_good = "Photosynthesis has two main stages: the light-dependent reactions where sunlight is absorbed, and the Calvin cycle where CO2 is converted."
    
    # weak answer
    student_answer_weak = "Photosynthesis is just about plants drinking water."

    # Execution Loop
    for i, answer in enumerate([student_answer_good, student_answer_weak]):
        print(f"\n{'='*20} Simulation {i+1} {'='*20}")
        print(f"Question: {question}")
        print(f"Student Answer: {answer}")
        
        # 1. Retrieve
        # We query using the question + answer keywords to find relevant truth
        query = question + " " + answer
        retrieved_context = retriever.retrieve(query)
        
        # 2. Generate
        result = generator.evaluate(question, answer, retrieved_context)
        
        # 3. Output
        print(f"\n---> Grade: {result['grade']}")
        print(f"---> Feedback: {result['feedback']}")

if __name__ == "__main__":
    main()

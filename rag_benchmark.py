import difflib

# --- Core RAG Logic (Reused) ---
class KnowledgeBase:
    def __init__(self):
        self.documents = [
            "Photosynthesis is the process used by plants, algae and certain bacteria to harness energy from sunlight and turn it into chemical energy.",
            "The two stages of photosynthesis are: the light-dependent reactions and the Calvin cycle.",
            "In the light-dependent reactions, chlorophyll absorbs energy from sunlight and then converts it into chemical energy with the use of water.",
            "The Calvin cycle uses the energy from short-lived electronically excited carriers to convert carbon dioxide and water into organic compounds.",
            "Mitochondria are the powerhouse of the cell, generating most of the chemical energy needed to power the cell's biochemical reactions."
        ]
    def get_all_docs(self): return self.documents

class Retriever:
    def __init__(self, kb): self.kb = kb
    def retrieve(self, query, top_k=2):
        docs = self.kb.get_all_docs()
        scored_docs = []
        for doc in docs:
            score = difflib.SequenceMatcher(None, query.lower(), doc.lower()).ratio()
            scored_docs.append((score, doc))
        scored_docs.sort(key=lambda x: x[0], reverse=True)
        return [doc for score, doc in scored_docs[:top_k]]

class Generator:
    def evaluate(self, question, student_answer, context):
        # MOCK Logic
        keywords = ["light-dependent", "calvin cycle", "sunlight", "energy"]
        matches = [kw for kw in keywords if kw in student_answer.lower()]
        
        if len(matches) >= 2: return "A"
        elif len(matches) > 0: return "C"
        else: return "F"

# --- Benchmark Logic ---

def run_benchmark():
    kb = KnowledgeBase()
    retriever = Retriever(kb)
    generator = Generator()
    
    # Test Data: (Question, Student Answer, Expected Grade)
    test_cases = [
        (
            "Explain the stages of photosynthesis.",
            "It involves light-dependent reactions and the Calvin cycle.",
            "A" # Has 'light-dependent' and 'calvin cycle'
        ),
        (
             "Explain the stages of photosynthesis.",
             "Plants use sunlight to make energy.",
             "A"
        ),
        (
            "Explain the stages of photosynthesis.",
            "I think it's about water.",
            "F" # No keywords
        ),
        (
            "Explain the stages of photosynthesis.",
            "Light-dependent reactions are cool.",
            "C" # Only 1 keyword
        ),
        (
            "Explain the stages of photosynthesis.",
            "The Calvin cycle is a dark reaction.",
            "C" # Only 1 keyword
        )
    ]
    
    print(f"Running Benchmark on {len(test_cases)} test cases...\n")
    
    correct_count = 0
    
    for i, (q, ans, expected) in enumerate(test_cases):
        # Pipeline
        context = retriever.retrieve(q + " " + ans)
        predicted_grade = generator.evaluate(q, ans, context)
        
        # Grading
        is_correct = (predicted_grade == expected)
        mark = "PASS" if is_correct else "FAIL"
        if is_correct: correct_count += 1
        
        print(f"Test Case #{i+1}: [{mark}]")
        print(f"  Input: {ans[:50]}...")
        print(f"  Expected: {expected} | Predicted: {predicted_grade}")
        print("-" * 30)

    score = (correct_count / len(test_cases)) * 100
    print(f"\nFinal Quality Score (Accuracy): {score:.2f}%")

if __name__ == "__main__":
    run_benchmark()

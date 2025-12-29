import unittest
from rag_sim import KnowledgeBase, Retriever, Generator

class TestRAGSystem(unittest.TestCase):
    def setUp(self):
        self.kb = KnowledgeBase()
        self.retriever = Retriever(self.kb)
        self.generator = Generator()

    def test_retrieval_relevance(self):
        """Test that the retriever finds the correct documents for a known query."""
        query = "light-dependent reactions"
        results = self.retriever.retrieve(query, top_k=1)
        self.assertTrue(len(results) > 0)
        # We expect the document about light-dependent reactions to be retrieved
        self.assertIn("light-dependent reactions", results[0])

    def test_generation_grade_a(self):
        """Test that a complete answer gets an A."""
        question = "Explain the stages of photosynthesis."
        # Answer containing both key terms
        answer = "It involves light-dependent reactions and the Calvin cycle."
        context = self.retriever.retrieve(question + " " + answer)
        
        result = self.generator.evaluate(question, answer, context)
        self.assertEqual(result['grade'], 'A')
        self.assertIn("Excellent", result['feedback'])

    def test_generation_grade_c(self):
        """Test that a partial answer gets a C."""
        question = "Explain the stages of photosynthesis."
        # Answer containing only one key term ('sunlight') to ensure C grade
        answer = "Plants use sunlight." 
        context = self.retriever.retrieve(question + " " + answer)
        
        result = self.generator.evaluate(question, answer, context)
        self.assertEqual(result['grade'], 'C')

    def test_generation_grade_f(self):
        """Test that an irrelevant answer gets an F."""
        question = "Explain the stages of photosynthesis."
        answer = "Mitochondria are the powerhouse of the cell."
        context = self.retriever.retrieve(question + " " + answer)
        
        result = self.generator.evaluate(question, answer, context)
        self.assertEqual(result['grade'], 'F')
        self.assertIn("Incorrect", result['feedback'])

if __name__ == '__main__':
    unittest.main()

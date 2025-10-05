#!/usr/bin/env python3
"""
Test script for Thoughtful AI Support Agent
Validates core functionality without requiring the Streamlit UI
"""

from difflib import SequenceMatcher

# Predefined knowledge base
KNOWLEDGE_BASE = {
    "questions": [
        {
            "question": "What does the eligibility verification agent (EVA) do?",
            "answer": "EVA automates the process of verifying a patient's eligibility and benefits information in real-time, eliminating manual data entry errors and reducing claim rejections."
        },
        {
            "question": "What does the claims processing agent (CAM) do?",
            "answer": "CAM streamlines the submission and management of claims, improving accuracy, reducing manual intervention, and accelerating reimbursements."
        },
        {
            "question": "How does the payment posting agent (PHIL) work?",
            "answer": "PHIL automates the posting of payments to patient accounts, ensuring fast, accurate reconciliation of payments and reducing administrative burden."
        },
        {
            "question": "Tell me about Thoughtful AI's Agents.",
            "answer": "Thoughtful AI provides a suite of AI-powered automation agents designed to streamline healthcare processes. These include Eligibility Verification (EVA), Claims Processing (CAM), and Payment Posting (PHIL), among others."
        },
        {
            "question": "What are the benefits of using Thoughtful AI's agents?",
            "answer": "Using Thoughtful AI's Agents can significantly reduce administrative costs, improve operational efficiency, and reduce errors in critical processes like claims management and payment posting."
        }
    ]
}

def calculate_similarity(str1, str2):
    """Calculate similarity ratio between two strings."""
    return SequenceMatcher(None, str1.lower(), str2.lower()).ratio()

def find_best_match(user_question, threshold=0.5):
    """Find the best matching question from the knowledge base."""
    best_match = None
    best_score = 0
    
    for item in KNOWLEDGE_BASE["questions"]:
        score = calculate_similarity(user_question, item["question"])
        
        # Boost score if key terms match
        user_lower = user_question.lower()
        question_lower = item["question"].lower()
        
        if "eva" in user_lower and "eva" in question_lower:
            score += 0.3
        elif "cam" in user_lower and "cam" in question_lower:
            score += 0.3
        elif "phil" in user_lower and "phil" in question_lower:
            score += 0.3
        elif "agent" in user_lower and "agent" in question_lower:
            score += 0.1
        elif "benefit" in user_lower and "benefit" in question_lower:
            score += 0.2
            
        if score > best_score:
            best_score = score
            best_match = item
    
    if best_score >= threshold:
        return best_match["answer"], best_score
    
    return None, best_score

def run_tests():
    """Run test cases to validate functionality."""
    test_cases = [
        # Direct matches
        ("What does EVA do?", True, "EVA question"),
        ("Tell me about CAM", True, "CAM question"),
        ("How does PHIL work?", True, "PHIL question"),
        ("What are the benefits?", True, "Benefits question"),
        ("Tell me about the agents", True, "General agents question"),
        
        # Variations
        ("what is eva", True, "EVA variation"),
        ("explain CAM to me", True, "CAM variation"),
        ("benefits of thoughtful ai", True, "Benefits variation"),
        
        # Out of scope
        ("What's the weather?", False, "Weather question"),
        ("How much does it cost?", False, "Pricing question"),
        
        # Edge cases
        ("", False, "Empty string"),
        ("   ", False, "Whitespace only"),
    ]
    
    print("=" * 70)
    print("THOUGHTFUL AI SUPPORT AGENT - TEST RESULTS")
    print("=" * 70)
    
    passed = 0
    failed = 0
    
    for question, should_match, test_name in test_cases:
        answer, score = find_best_match(question)
        matched = answer is not None
        
        status = "✓ PASS" if matched == should_match else "✗ FAIL"
        
        if matched == should_match:
            passed += 1
        else:
            failed += 1
        
        print(f"\n{status} | {test_name}")
        print(f"  Question: '{question}'")
        print(f"  Score: {score:.3f}")
        print(f"  Expected Match: {should_match}, Got Match: {matched}")
        
        if matched and answer:
            print(f"  Answer: {answer[:80]}...")
    
    print("\n" + "=" * 70)
    print(f"SUMMARY: {passed} passed, {failed} failed out of {len(test_cases)} tests")
    print("=" * 70)
    
    return failed == 0

if __name__ == "__main__":
    success = run_tests()
    exit(0 if success else 1)

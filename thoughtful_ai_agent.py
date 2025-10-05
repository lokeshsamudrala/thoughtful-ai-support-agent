import streamlit as st
from difflib import SequenceMatcher

# Knowledge base - hardcoded as per requirements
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

def get_similarity(s1, s2):
    """Basic string similarity using SequenceMatcher"""
    return SequenceMatcher(None, s1.lower(), s2.lower()).ratio()

def find_answer(user_input):
    """
    Find the best matching answer from knowledge base
    Returns answer if found, None otherwise
    """
    best_score = 0
    best_answer = None
    
    for item in KNOWLEDGE_BASE["questions"]:
        score = get_similarity(user_input, item["question"])
        
        # boost score for specific keywords
        # this helps with variations like "what is EVA" vs "what does EVA do"
        user_lower = user_input.lower()
        q_lower = item["question"].lower()
        
        if "eva" in user_lower and "eva" in q_lower:
            score += 0.3
        elif "cam" in user_lower and "cam" in q_lower:
            score += 0.3
        elif "phil" in user_lower and "phil" in q_lower:
            score += 0.3
        elif "benefit" in user_lower and "benefit" in q_lower:
            score += 0.2
        elif "agent" in user_lower and "agent" in q_lower:
            score += 0.1
        
        if score > best_score:
            best_score = score
            best_answer = item["answer"]
    
    # only return if we're confident enough
    if best_score >= 0.5:
        return best_answer
    return None

def main():
    st.set_page_config(page_title="Thoughtful AI Support", page_icon="🤖")
    
    st.title("🤖 Thoughtful AI Support Agent")
    st.markdown("---")
    st.write("Ask me about EVA, CAM, PHIL, or the benefits of Thoughtful AI's agents!")
    
    # chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # show previous messages
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])
    
    # user input
    if prompt := st.chat_input("Type your question here..."):
        if not prompt.strip():
            st.warning("Please enter a question")
            return
        
        # add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.write(prompt)
        
        # get response
        answer = find_answer(prompt)
        
        if answer:
            response = answer
        else:
            # fallback for out-of-scope questions
            response = ("I can help you with questions about Thoughtful AI's automation agents - "
                       "EVA (Eligibility Verification), CAM (Claims Processing), and PHIL (Payment Posting). "
                       "Could you ask about one of these?")
        
        # add bot response
        st.session_state.messages.append({"role": "assistant", "content": response})
        with st.chat_message("assistant"):
            st.write(response)
    
    # sidebar
    with st.sidebar:
        st.header("About")
        st.info("This agent answers questions about Thoughtful AI's healthcare automation agents.")
        
        st.header("Try asking:")
        st.markdown("""
        - What does EVA do?
        - Tell me about CAM
        - How does PHIL work?
        - What are the benefits?
        """)
        
        if st.button("Clear Chat"):
            st.session_state.messages = []
            st.rerun()

if __name__ == "__main__":
    main()

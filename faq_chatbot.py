import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# 1. FAQ Data (Questions and Answers)
faqs = {
    "What is CodeAlpha?": "CodeAlpha is a leading software development company providing hands-on internship opportunities in AI, Web Development, and more.",
    "How do I submit my internship tasks?": "You need to upload your source code to GitHub, share a project video on LinkedIn tagging @CodeAlpha, and submit the details in the provided submission form.",
    "How many tasks do I need to complete?": "You must complete a minimum of 2 or 3 tasks from the assigned task list to earn your certificate.",
    "Will I receive a certificate after the internship?": "Yes, upon successfully completing and submitting the required tasks, you will receive a QR-verified Completion Certificate.",
    "What programming language should I use for AI tasks?": "Python is recommended as it has strong library support for Machine Learning, NLP, and Deep Learning.",
}

# 2. Extract Questions and Answers
questions = list(faqs.keys())
answers = list(faqs.values())

# 3. Helper function to find best matching answer using Cosine Similarity
def get_bot_response(user_query):
    # Combine user query with dataset questions for TF-IDF vectorization
    corpus = questions + [user_query]
    vectorizer = TfidfVectorizer().fit_transform(corpus)
    
    # Calculate cosine similarity between the user query (last item) and all FAQ questions
    similarity_scores = cosine_similarity(vectorizer[-1], vectorizer[:-1]).flatten()
    best_match_idx = similarity_scores.argmax()
    
    # Threshold check for relevance
    if similarity_scores[best_match_idx] > 0.2:
        return answers[best_match_idx]
    else:
        return "I'm sorry, I couldn't find a matching answer in my FAQ database. Please ask another question!"

# 4. Streamlit UI
st.set_page_config(page_title="FAQ Chatbot", page_icon="🤖")
st.title("🤖 FAQ Assistant Chatbot")
st.write("Ask me anything about the internship program!")

# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display prior chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User Input
if user_input := st.chat_input("Type your question here..."):
    # Display user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    # Generate and display bot response
    bot_response = get_bot_response(user_input)
    st.session_state.messages.append({"role": "assistant", "content": bot_response})
    with st.chat_message("assistant"):
        st.write(bot_response)
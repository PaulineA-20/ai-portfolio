
import streamlit as st
import datetime
import json

# Configure the page
st.set_page_config(
    page_title="Health Information Chatbot",
    page_icon="🏥",
    layout="wide"
)

# Title and description
st.title("🏥 Health Information Chatbot")
st.subheader("Basic health guidance for common conditions")

st.info("""
⚠️ **Important:** This chatbot provides general health information only. 
Always consult qualified healthcare professionals for proper medical diagnosis and treatment.
""")

# Health information database (same as above)
health_info = {
    "fever": {
        "symptoms": ["high temperature", "chills", "sweating", "headache"],
        "advice": "Rest, drink fluids, take paracetamol if available. See a doctor if fever persists over 3 days or exceeds 39°C.",
        "when_to_seek_help": "Seek immediate help if: difficulty breathing, persistent vomiting, severe headache, rash"
    },
    "diarrhea": {
        "symptoms": ["loose stools", "stomach cramps", "dehydration"],
        "advice": "Drink ORS (oral rehydration solution), eat bland foods, avoid dairy. Rest.",
        "when_to_seek_help": "Seek help if: blood in stool, severe dehydration, high fever, symptoms last over 5 days"
    },
    "cough": {
        "symptoms": ["persistent cough", "throat irritation", "phlegm"],
        "advice": "Drink warm liquids, honey (if available), rest. Avoid smoking.",
        "when_to_seek_help": "Seek help if: coughing blood, difficulty breathing, chest pain, fever with cough"
    },
    "headache": {
        "symptoms": ["head pain", "tension", "sensitivity to light"],
        "advice": "Rest in quiet, dark room. Drink water. Gentle head massage. Paracetamol if available.",
        "when_to_seek_help": "Seek immediate help if: sudden severe headache, vision changes, neck stiffness, confusion"
    }
}

def find_relevant_condition(user_input):
    """Find the most relevant health condition based on user input"""
    user_input = user_input.lower()
    
    for condition, info in health_info.items():
        if condition in user_input:
            return condition, info
        
        for symptom in info["symptoms"]:
            if symptom in user_input:
                return condition, info
    
    return None, None

def generate_health_response(user_input):
    """Generate a helpful health response"""
    condition, info = find_relevant_condition(user_input)
    
    if condition and info:
        return f"""
🏥 **Information about {condition.title()}:**

**Common symptoms:** {', '.join(info['symptoms'])}

**Recommended care:** {info['advice']}

⚠️ **When to seek medical help:** {info['when_to_seek_help']}

---
*This is general information only. Always consult a healthcare professional for proper diagnosis and treatment.*
        """
    else:
        return """
I understand you're looking for health information. Here are some general recommendations:

✅ **General Health Tips:**
- Stay hydrated (drink clean water)
- Get adequate rest
- Eat nutritious foods when available
- Practice good hygiene
- Seek professional medical help when symptoms are severe

⚠️ **Always seek immediate medical attention for:**
- Difficulty breathing
- Severe pain
- High fever (above 39°C/102°F)
- Persistent vomiting
- Any concerning symptoms

*Please consult a healthcare professional for proper medical advice.*
        """

# Chat interface
st.subheader("💬 Ask about your health concern")

# User input
user_question = st.text_area(
    "Describe your symptoms or health question:",
    placeholder="For example: I have a fever and headache...",
    height=100
)

if st.button("Get Health Information", type="primary"):
    if user_question:
        with st.spinner("Analyzing your question..."):
            response = generate_health_response(user_question)
            st.markdown("### 🤖 Health Information:")
            st.markdown(response)
            
            # Log the conversation (in a real app, save to database)
            st.session_state.last_interaction = {
                "timestamp": datetime.datetime.now(),
                "question": user_question,
                "response": response
            }
    else:
        st.warning("Please enter your health question or symptoms.")

# Sidebar with additional information
st.sidebar.header("📚 Health Resources")
st.sidebar.markdown("""
**Emergency Numbers:**
- Emergency: 911 (US) / Local emergency number
- Poison Control: Check local number

**When to Seek Immediate Help:**
- Difficulty breathing
- Chest pain
- Severe bleeding
- Loss of consciousness
- Severe allergic reactions

**Prevention Tips:**
- Wash hands frequently
- Eat balanced meals
- Exercise regularly
- Get adequate sleep
- Stay hydrated
""")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
Built for the Gates AI Fellowship Program | Focus: Global Health Access
</div>
""", unsafe_allow_html=True)

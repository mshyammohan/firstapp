import streamlit as st
from openai import OpenAI


# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="Shyam's AI Prompt Enhancer",
    page_icon="✨",
    layout="centered"
)


# ---------------------------------------------------------
# TITLE
# ---------------------------------------------------------

st.title("✨ Shyam's AI Prompt Enhancer")

st.write(
    "Enter your Role, Context, and Task. "
    "The app will create an enhanced prompt for you."
)

st.info(
    "This app generates a prompt only. "
    "It does NOT execute the task contained in your prompt."
)


# ---------------------------------------------------------
# OPENAI API KEY
# ---------------------------------------------------------

api_key = st.text_input(
    "OpenAI API Key",
    type="password",
    placeholder="sk-...",
    help="Your API key is used only for the OpenAI request."
)


# ---------------------------------------------------------
# USER INPUTS
# ---------------------------------------------------------

role = st.text_area(
    "Role",
    placeholder="Example: You are an experienced travel planner.",
    height=100
)

context = st.text_area(
    "Context",
    placeholder="Example: I am planning a trip to Meghalaya.",
    height=150
)

task = st.text_area(
    "Task",
    placeholder="Example: Help me plan a 5-day trip.",
    height=150
)


# ---------------------------------------------------------
# GENERATE BUTTON
# ---------------------------------------------------------

if st.button("✨ Generate Enhanced Prompt", type="primary"):

    # Check that all fields have been filled
    if not api_key:
        st.error("Please enter your OpenAI API key.")

    elif not role.strip():
        st.error("Please enter a Role.")

    elif not context.strip():
        st.error("Please enter the Context.")

    elif not task.strip():
        st.error("Please enter the Task.")

    else:

        try:
            # -------------------------------------------------
            # CREATE OPENAI CLIENT
            # -------------------------------------------------

            client = OpenAI(api_key=api_key)


            # -------------------------------------------------
            # INSTRUCTION FOR THE MODEL
            # -------------------------------------------------

            instructions = """
You are an expert prompt engineer.

Your job is to transform the user's Role, Context, and Task
into a high-quality enhanced prompt.

IMPORTANT:

1. Output ONLY the enhanced prompt.
2. Do NOT answer or execute the user's Task.
3. Preserve the user's original intent.
4. Add useful specificity, structure, constraints, and desired
   output format when appropriate.
5. Identify important missing information or assumptions.
6. The enhanced prompt MUST explicitly instruct GPT to clarify
   important assumptions with the user BEFORE responding.
7. Do not invent facts that the user did not provide.
8. Make the final prompt clear, practical, and ready to copy
   and paste into GPT.
9. Do not explain what you changed.
10. Do not include headings such as "Enhanced Prompt" in your
    output unless they are genuinely useful inside the prompt.

The final output must be ONLY the enhanced prompt.
"""


            # -------------------------------------------------
            # BUILD INPUT FOR OPENAI
            # -------------------------------------------------

            user_input = f"""
ROLE:
{role}

CONTEXT:
{context}

TASK:
{task}
"""


            # -------------------------------------------------
            # CALL OPENAI RESPONSES API
            # -------------------------------------------------

            with st.spinner("Creating your enhanced prompt..."):

                response = client.responses.create(
                    model="gpt-5.5",
                    instructions=instructions,
                    input=user_input
                )


            # -------------------------------------------------
            # GET GENERATED TEXT
            # -------------------------------------------------

            enhanced_prompt = response.output_text


            # -------------------------------------------------
            # DISPLAY RESULT
            # -------------------------------------------------

            st.success("Enhanced prompt created!")

            st.subheader("Your Enhanced Prompt")

            st.text_area(
                "Copy your prompt from here:",
                value=enhanced_prompt,
                height=400
            )


        except Exception as e:

            st.error(
                "Something went wrong while communicating with OpenAI."
            )

            st.exception(e)
import streamlit as st
import requests
import json

# -----------------------------
# SESSION STATE
# -----------------------------

if "notes" not in st.session_state:
    st.session_state.notes = ""

if "transcript" not in st.session_state:
    st.session_state.transcript = ""

if "flashcards" not in st.session_state:
    st.session_state.flashcards = []

if "pdf_path" not in st.session_state:
    st.session_state.pdf_path = ""

if "generated" not in st.session_state:
    st.session_state.generated = False

# -----------------------------
# PAGE CONFIG
# -----------------------------

st.set_page_config(
    page_title="Lecture Notes Generator",
    page_icon="🎓",
    layout="wide"
)

# -----------------------------
# SIDEBAR HISTORY
# -----------------------------

st.sidebar.markdown("## 📚 Lecture History")

try:

    history_response = requests.get(
        "https://lecture-notes-generator-bi5x.onrender.com/history"
    )

    if history_response.status_code == 200:

        lectures = history_response.json().get(
            "lectures",
            []
        )

        if not lectures:

            st.sidebar.markdown("""
### 👋 Welcome

Upload your first lecture.

Generated:

- 📝 Notes
- 🧠 Flashcards
- 🎙️ Transcript

will appear here automatically.
""")

        else:

            st.sidebar.caption(
                f"{len(lectures)} lectures saved"
            )

            for lecture in lectures:

                lecture_id = lecture[0]
                lecture_title = lecture[1]

                display_title = (
                    lecture_title[:25] + "..."
                    if len(lecture_title) > 25
                    else lecture_title
                )

                if st.sidebar.button(
                    f"🎥 {display_title}",
                    key=f"lecture_{lecture_id}",
                    use_container_width=True
                ):

                    lecture_response = requests.get(
                        f"https://lecture-notes-generator-bi5x.onrender.com/history/{lecture_id}"
                    )

                    if lecture_response.status_code == 200:

                        data = lecture_response.json()

                        st.session_state.notes = data[
                            "notes"
                        ]

                        st.session_state.transcript = data[
                            "transcript"
                        ]

                        try:

                            st.session_state.flashcards = (
                                json.loads(
                                    data["flashcards"]
                                )
                            )

                        except Exception:

                            st.session_state.flashcards = []

                        st.session_state.generated = True

                        st.rerun()

except Exception:

    st.sidebar.error(
        "History API unavailable"
    )

# -----------------------------
# MAIN PAGE
# -----------------------------

st.title("🎓 Lecture Voice-to-Notes Generator")

st.markdown("""
Upload a lecture recording and automatically generate:

- 📝 Lecture Notes
- 🧠 Study Flashcards
- 📄 PDF Notes
- 🎙️ Speech-to-Text Transcript
- 💬 Chat With Lecture
""")

# -----------------------------
# FILE UPLOAD
# -----------------------------

uploaded_file = st.file_uploader(
    "Upload Lecture",
    type=["mp3", "wav", "m4a", "mp4"]
)

# -----------------------------
# GENERATE NOTES
# -----------------------------

if uploaded_file:

    st.success(
        f"✅ Uploaded: {uploaded_file.name}"
    )

    if st.button("🚀 Generate Notes"):

        

        files = {
            "file": (
                uploaded_file.name,
                uploaded_file,
                uploaded_file.type
            )
        }

        upload_response = requests.post(
            "https://lecture-notes-generator-bi5x.onrender.com/upload",
            files=files
        )

        if upload_response.status_code == 200:

            with st.spinner(
                "🎙️ Transcribing lecture and generating content..."
            ):

                pdf_response = requests.post(
                    "https://lecture-notes-generator-bi5x.onrender.com/generate-pdf"
                )

                flashcard_response = requests.post(
                    "https://lecture-notes-generator-bi5x.onrender.com/generate-flashcards"
                )

            if pdf_response.status_code == 200:

                result = pdf_response.json()

                st.session_state.transcript = result[
                    "transcript"
                ]

                st.session_state.notes = result[
                    "notes"
                ]

                st.session_state.pdf_path = result[
                    "pdf_path"
                ]

                if flashcard_response.status_code == 200:

                    flashcard_data = (
                        flashcard_response.json()
                    )

                    st.session_state.flashcards = (
                        flashcard_data.get(
                            "flashcards",
                            []
                        )
                    )

                else:

                    st.session_state.flashcards = []

                st.session_state.generated = True

                st.success(
                    "✅ Content Generated Successfully"
                )

            else:

                st.error(
                    "❌ Notes generation failed"
                )

        else:

            st.error(
                "❌ Upload failed"
            )

# -----------------------------
# DISPLAY CONTENT
# -----------------------------

if st.session_state.generated:

    tab1, tab2, tab3 = st.tabs(
        [
            "📝 Notes",
            "🧠 Flashcards",
            "🎙️ Transcript"
        ]
    )

    # NOTES

    with tab1:

        st.markdown(
            st.session_state.notes
        )

    # FLASHCARDS

    with tab2:

        if st.session_state.flashcards:

            for i, card in enumerate(
                st.session_state.flashcards,
                start=1
            ):

                with st.expander(
                    f"🧠 Flashcard {i}"
                ):

                    st.markdown(
                        f"### Q: {card['question']}"
                    )

                    st.success(
                        card["answer"]
                    )

        else:

            st.warning(
                "⚠️ No flashcards available."
            )

    # TRANSCRIPT

    with tab3:

        st.text_area(
            "Transcript",
            st.session_state.transcript,
            height=500
        )

    st.divider()

    # PDF DOWNLOAD

    try:

        if st.session_state.pdf_path:

            with open(
                st.session_state.pdf_path,
                "rb"
            ) as pdf_file:

                st.download_button(
                    label="📄 Download Notes PDF",
                    data=pdf_file,
                    file_name="lecture_notes.pdf",
                    mime="application/pdf"
                )

    except Exception:

        st.warning(
            "PDF file not found."
        )

    st.divider()

    # CHAT

    st.subheader(
        "💬 Chat With Lecture"
    )

    question = st.text_input(
        "Ask anything about this lecture"
    )

    if st.button("🤖 Ask AI"):

        if question.strip():

            with st.spinner(
                "Thinking..."
            ):

                response = requests.post(
                    "https://lecture-notes-generator-bi5x.onrender.com/ask",
                    json={
                        "question": question
                    }
                )

            if response.status_code == 200:

                answer = response.json()[
                    "answer"
                ]

                st.success(
                    answer
                )

            else:

                st.error(
                    "Failed to get answer."
                )
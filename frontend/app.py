import os
import tempfile

import ollama
import streamlit as st

from transcriber import transcribe_audio


st.set_page_config(
    page_title="AI Meeting Assistant",
    page_icon="🎙️",
    layout="wide",
)

st.title("🎙️ AI Meeting Assistant")
st.write("Upload a meeting recording to generate a structured AI summary.")

uploaded_file = st.file_uploader(
    "Upload meeting audio",
    type=["mp3", "wav", "mp4", "m4a"],
)

if uploaded_file is not None:
    st.audio(uploaded_file)

    if st.button("Generate summary", type="primary"):
        suffix = os.path.splitext(uploaded_file.name)[1] or ".wav"
        temp_path = None

        try:
            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
                temp_file.write(uploaded_file.getbuffer())
                temp_path = temp_file.name

            with st.spinner("Transcribing your recording..."):
                transcript = transcribe_audio(temp_path)

            if not transcript:
                st.warning("No speech was detected in this recording.")
                st.stop()

            st.subheader("Transcript")
            st.text_area("Transcribed text", transcript, height=250)

            # Keep the prompt within a manageable size for a local Llama model.
            prompt_transcript = transcript[:12000]

            with st.spinner("Generating meeting summary with Llama 3..."):
                response = ollama.chat(
                    model="llama3",
                    messages=[
                        {
                            "role": "system",
                            "content": (
                                "You are a careful meeting assistant. Do not invent "
                                "decisions, owners, dates, or action items that are not "
                                "supported by the transcript. Mark missing details as "
                                "Not specified."
                            ),
                        },
                        {
                            "role": "user",
                            "content": (
                                "Summarize this meeting using these sections: "
                                "Executive Summary, Key Decisions, Action Items "
                                "(include owners only when stated), Challenges Discussed, "
                                "and Next Steps.\n\nTranscript:\n"
                                f"{prompt_transcript}"
                            ),
                        },
                    ],
                )

            summary = response["message"]["content"].strip()
            st.subheader("Meeting Summary")
            st.markdown(summary)

            st.download_button(
                "Download summary",
                data=summary,
                file_name="meeting_summary.txt",
                mime="text/plain",
            )

            if len(transcript) > len(prompt_transcript):
                st.info(
                    "The transcript is displayed in full, but only its first "
                    "12,000 characters were sent to the local language model."
                )

        except Exception as exc:
            st.error(f"Could not process this recording: {exc}")
        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)

from transformers import pipeline

summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def summarize_text(text):
    if len(text) < 20:
        return "Audio too short."
    return summarizer(text, max_length=120, min_length=30, do_sample=False)[0]["summary_text"]


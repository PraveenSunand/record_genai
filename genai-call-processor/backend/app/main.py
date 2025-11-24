from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd 
import os
from app.utils.downloader import download_audio
from app.utils.transcriber import transcribe_audio
from app.utils.summarizer import summarize_text

app = FastAPI()

# Enable React CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "../data/uploads"
AUDIO_DIR = "../data/audio"
OUTPUT_DIR = "../data/output"

@app.post("/process-sheet/")
async def process_sheet(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    # Save uploaded sheet
    with open(file_path, "wb") as f:
        f.write(await file.read())

    df = pd.read_csv(file_path)

    # Create new columns
    df["transcript"] = ""
    df["summary"] = ""

    for idx, row in df.iterrows():
        audio_url = row["recording_link"]

        # Step 1 — Download audio
        audio_path = download_audio(audio_url, AUDIO_DIR, idx)

        # Step 2 — Transcription
        transcript = transcribe_audio(audio_path)

        # Step 3 — Summarization
        summary = summarize_text(transcript)

        # Insert into dataframe
        df.at[idx, "transcript"] = transcript
        df.at[idx, "summary"] = summary

    # Save new sheet
    output_path = os.path.join(OUTPUT_DIR, "updated_" + file.filename)
    df.to_csv(output_path, index=False)

    return {"message": "Processing completed", "download_file": output_path}

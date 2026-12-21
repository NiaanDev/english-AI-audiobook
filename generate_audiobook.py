import io
import os
import re
import sys
import wave
from pathlib import Path
from typing import List, Tuple

from google import genai
from google.genai import types

# ==========================================
# CONFIGURATION
# ==========================================

MODEL = "gemini-3.8-flash-tts"
OUTPUT_DIR = Path(__file__).resolve().parent / "output"
OUTPUT_FILE = OUTPUT_DIR / "Episode_01_Daily_Standup.wav"

# Chunking limits to keep each TTS request within safe duration/token bounds
MAX_TURNS_PER_CHUNK = 18
MAX_CHARS_PER_CHUNK = 1800

# Speaker voices (both male voices matching the persona descriptions)
# Charon: Informative, mature, professional male voice
# Puck: Natural, relaxed, younger male voice
SPEAKER_VOICES = {
    "Alex": "Charon",
    "Daniel": "Puck",
}

SPEAKER_STYLES = {
    "Alex": (
        "Mature adult male project manager. "
        "Calm, professional, clear, and steady. "
        "Speak at a moderate pace with a neutral English accent."
    ),
    "Daniel": (
        "Younger adult male software developer. "
        "Natural, relaxed, polite, and conversational. "
        "Speak at a moderate pace with a neutral English accent."
    ),
}

# ==========================================
# FULL DIALOGUE
# ==========================================

DIALOGUE: List[Tuple[str, str]] = [
    ("Alex", "Good morning, Daniel. How are you today?"),
    ("Daniel", "Good morning, Alex. I'm good, thank you. How about you?"),
    ("Alex", "I'm doing well. Are you ready for our daily meeting?"),
    ("Daniel", "Yes, I'm ready."),
    ("Alex", "Great. Let's start. First, I'd like to hear about your progress on the login page. How is it going?"),
    ("Daniel", "It's going well. I finished the login form yesterday. Now I'm working on the authentication process."),
    ("Alex", "Okay. Can you explain what you've done so far?"),
    ("Daniel", "Sure. I created the login form using HTML and CSS. Then I added JavaScript validation to check the email and password fields. If the user leaves a field empty, the system shows an error message."),
    ("Alex", "That sounds good. Have you connected it to the backend yet?"),
    ("Daniel", "Not yet. I'm waiting for the API from the backend team."),
    ("Alex", "I see. Do you know when the API will be ready?"),
    ("Daniel", "I think it will be ready today, but I'm not completely sure."),
    ("Alex", "Okay. Please check with the backend team after this meeting."),
    ("Daniel", "Sure. I'll contact them."),

    # PART 2 - DISCUSSING A BUG
    ("Alex", "Is there anything blocking your work right now?"),
    ("Daniel", "Yes, actually. I found a problem with the password validation."),
    ("Alex", "What kind of problem?"),
    ("Daniel", "The system accepts passwords that are too short. For example, a user can enter only three characters, and the form still accepts it."),
    ("Alex", "That's not good. Is it a frontend issue or a backend issue?"),
    ("Daniel", "I think it's a frontend issue. The validation function doesn't check the minimum password length"),
    ("Alex", "Have you tried to fix it?"),
    ("Daniel", "Yes. I added a condition to check if the password has at least eight characters"),
    ("Alex", "Does it work now?"),
    ("Daniel", "It works in my local environment, but I haven't tested all the cases yet"),
    ("Alex", "Okay. Please test it with different passwords. Try an empty password, a short password, and a valid password"),
    ("Daniel", "Sure. I'll test those cases"),
    ("Alex", "Also, please make sure the error message is clear for the user"),
    ("Daniel", "Understood. I'll update the message too"),
    ("Alex", "Good. Let me know if you need help"),
    ("Daniel", "Thanks. I think I can handle it"),

    # PART 3 - DEADLINE AND PRIORITIES
    ("Alex", "Let's talk about the deadline. We need to finish the login page by Wednesday"),
    ("Daniel", "Okay. I think I can finish it by Wednesday, but I need the API today"),
    ("Alex", "That's reasonable. What if the API is delayed?"),
    ("Daniel", "If the API is delayed, I can continue testing the frontend. But I won't be able to finish the integration"),
    ("Alex", "I understand. Let's make a plan. Today, you finish the validation and test the form. Tomorrow, you connect the frontend to the API"),
    ("Daniel", "That sounds good"),
    ("Alex", "Then on Wednesday morning, we can review the login page together"),
    ("Daniel", "Sure. I'll prepare it for the review"),
    ("Alex", "Do you have any other tasks this week?"),
    ("Daniel", "Yes. I also need to fix the dashboard layout"),
    ("Alex", "Which task is more important right now?"),
    ("Daniel", "The login page is more important because it's part of the current release"),
    ("Alex", "Agreed. Let's focus on the login page first. You can work on the dashboard after that"),
    ("Daniel", "Okay. I'll prioritize the login page"),

    # PART 4 - ASKING FOR CLARIFICATION
    ("Alex", "Before we finish, I have one more question. Can you make the login page responsive?"),
    ("Daniel", "Sorry, could you explain what you mean by responsive?"),
    ("Alex", "I mean the page should work well on different screen sizes, such as laptops, tablets, and mobile phones"),
    ("Daniel", "Oh, I see. Yes, I can do that"),
    ("Alex", "Great. Is it already responsive?"),
    ("Daniel", "It's responsive on laptops, but I haven't tested it on mobile phones yet"),
    ("Alex", "Okay. Please check the mobile layout too"),
    ("Daniel", "Sure. Should I use the same design for mobile and desktop?"),
    ("Alex", "Yes, but you can adjust the layout for smaller screens. The important thing is that the form remains easy to use"),
    ("Daniel", "Understood. I'll check it"),
    ("Alex", "Perfect. Do you have any questions for me?"),
    ("Daniel", "Yes. Do we have a design reference for the mobile login page?"),
    ("Alex", "Good question. I'll send you the design file after this meeting"),
    ("Daniel", "Great. That will help me"),

    # PART 5 - CLOSING THE MEETING
    ("Alex", "Okay, let's summarize today's tasks"),
    ("Daniel", "Sure"),
    ("Alex", "First, finish the password validation and test different cases"),
    ("Daniel", "Right"),
    ("Alex", "Second, contact the backend team and check the API status"),
    ("Daniel", "Okay"),
    ("Alex", "Third, test the login page on mobile devices"),
    ("Daniel", "Got it"),
    ("Alex", "And tomorrow, we'll work on the API integration"),
    ("Daniel", "Yes. I'll send you an update before the end of the day"),
    ("Alex", "Perfect. Thanks for the update, Daniel"),
    ("Daniel", "Thank you, Alex"),
    ("Alex", "Have a good day. See you tomorrow"),
    ("Daniel", "You too. See you."),
]


def chunk_dialogue(
    dialogue: List[Tuple[str, str]],
    max_turns: int = MAX_TURNS_PER_CHUNK,
    max_chars: int = MAX_CHARS_PER_CHUNK,
) -> List[List[Tuple[str, str]]]:
    """Split dialogue into safe chunks without breaking individual turns or order."""
    chunks: List[List[Tuple[str, str]]] = []
    current_chunk: List[Tuple[str, str]] = []
    current_chars = 0

    for speaker, text in dialogue:
        turn_len = len(text)
        exceeds_turns = len(current_chunk) >= max_turns
        exceeds_chars = current_chunk and (current_chars + turn_len > max_chars)

        if exceeds_turns or exceeds_chars:
            chunks.append(current_chunk)
            current_chunk = []
            current_chars = 0

        current_chunk.append((speaker, text))
        current_chars += turn_len

    if current_chunk:
        chunks.append(current_chunk)

    return chunks


def build_speech_config() -> types.SpeechConfig:
    """Build multi-speaker voice configuration for Gemini TTS."""
    speaker_configs = [
        types.SpeakerVoiceConfig(
            speaker=speaker,
            voice_config=types.VoiceConfig(
                prebuilt_voice_config=types.PrebuiltVoiceConfig(
                    voice_name=voice_name
                )
            ),
        )
        for speaker, voice_name in SPEAKER_VOICES.items()
    ]
    return types.SpeechConfig(
        multi_speaker_voice_config=types.MultiSpeakerVoiceConfig(
            speaker_voice_configs=speaker_configs
        )
    )


def build_parts(chunk: List[Tuple[str, str]]) -> List[types.Part]:
    """Convert dialogue turns into Gemini Part objects with SpeechMetadata."""
    parts: List[types.Part] = []
    for speaker, text in chunk:
        style = SPEAKER_STYLES.get(speaker, "Natural, clear, moderate pace.")
        parts.append(
            types.Part(
                text=text,
                speech_metadata=types.SpeechMetadata(
                    speaker=speaker,
                    style=style,
                ),
            )
        )
    return parts


def extract_pcm_from_response(response: types.GenerateContentResponse) -> Tuple[bytes, int, int, int]:
    """Extract raw PCM frames and audio parameters (channels, sampwidth, framerate)."""
    if not response.candidates:
        raise RuntimeError("No candidates returned by Gemini TTS API.")

    candidate = response.candidates[0]
    if not candidate.content or not candidate.content.parts:
        raise RuntimeError("Empty content parts in Gemini TTS response.")

    for part in candidate.content.parts:
        if part.inline_data and part.inline_data.data:
            raw_bytes = part.inline_data.data
            mime_type = (part.inline_data.mime_type or "").lower()

            # WAV container starts with RIFF header
            if raw_bytes[:4] == b"RIFF" or "wav" in mime_type:
                with wave.open(io.BytesIO(raw_bytes), "rb") as wf:
                    return (
                        wf.readframes(wf.getnframes()),
                        wf.getnchannels(),
                        wf.getsampwidth(),
                        wf.getframerate(),
                    )

            # Raw 16-bit Linear PCM (e.g. audio/L16;rate=24000)
            rate_match = re.search(r"rate=(\d+)", mime_type)
            sample_rate = int(rate_match.group(1)) if rate_match else 24000
            return raw_bytes, 1, 2, sample_rate

    raise RuntimeError("No audio inline_data found in Gemini TTS response.")


def generate_chunk_audio(
    client: genai.Client,
    chunk: List[Tuple[str, str]],
    speech_config: types.SpeechConfig,
) -> Tuple[bytes, int, int, int]:
    """Generate multi-speaker audio for a single dialogue chunk."""
    response = client.models.generate_content(
        model=MODEL,
        contents=[
            types.Content(
                role="user",
                parts=build_parts(chunk),
            )
        ],
        config=types.GenerateContentConfig(
            response_modalities=["AUDIO"],
            speech_config=speech_config,
        ),
    )
    return extract_pcm_from_response(response)


def save_merged_wav(
    audio_segments: List[Tuple[bytes, int, int, int]],
    output_path: Path,
    pause_seconds: float = 0.25,
) -> None:
    """Merge audio segments into a single WAV file with a brief pause between chunks."""
    if not audio_segments:
        raise ValueError("No audio segments to save.")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    _, channels, sampwidth, framerate = audio_segments[0]
    silence_frames = b"\x00" * int(framerate * pause_seconds) * channels * sampwidth

    with wave.open(str(output_path), "wb") as out_wav:
        out_wav.setnchannels(channels)
        out_wav.setsampwidth(sampwidth)
        out_wav.setframerate(framerate)

        for idx, (frames, ch, sw, fr) in enumerate(audio_segments):
            if (ch, sw, fr) != (channels, sampwidth, framerate):
                raise ValueError(
                    f"Audio format mismatch in chunk {idx + 1}: "
                    f"expected {(channels, sampwidth, framerate)}, got {(ch, sw, fr)}"
                )
            if idx > 0 and pause_seconds > 0:
                out_wav.writeframes(silence_frames)
            out_wav.writeframes(frames)


def main() -> None:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print(
            "Error: GEMINI_API_KEY environment variable is not set.\n"
            "Set it before running, for example in PowerShell:\n"
            '  $env:GEMINI_API_KEY="your-api-key-here"',
            file=sys.stderr,
        )
        sys.exit(1)

    client = genai.Client(
        api_key=api_key,
        http_options={"api_version": "v1beta"},
    )
    speech_config = build_speech_config()
    chunks = chunk_dialogue(DIALOGUE)

    print(f"Generating multi-speaker audiobook ({len(DIALOGUE)} turns in {len(chunks)} chunks)...")
    audio_segments: List[Tuple[bytes, int, int, int]] = []

    for index, chunk in enumerate(chunks, start=1):
        print(f"  -> Generating chunk {index}/{len(chunks)} ({len(chunk)} turns)...")
        segment = generate_chunk_audio(client, chunk, speech_config)
        audio_segments.append(segment)

    save_merged_wav(audio_segments, OUTPUT_FILE)
    print(f"\nAudio generation completed!")
    print(f"Saved to: {OUTPUT_FILE.resolve()}")
    print("Format: WAV")


if __name__ == "__main__":
    main()

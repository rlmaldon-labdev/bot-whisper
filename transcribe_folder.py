#!/usr/bin/env python3
import argparse
import json
import logging
import shutil
import subprocess
import os
import sys
import gc
import re
import time
import urllib.request
import urllib.error
from datetime import timedelta
from pathlib import Path
from typing import Any, Dict, List, Optional

# --- Configuration ---
AUDIO_EXTS_DEFAULT = {".wav", ".mp3", ".m4a", ".ogg", ".flac", ".opus", ".webm", ".mp4"}
OLLAMA_API_URL = "http://localhost:11434/api/generate"

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S"
)
logger = logging.getLogger(__name__)

def safe_name(path: Path) -> str:
    """Returns a safe filename (no spaces, special chars)."""
    return path.stem.replace(" ", "_").replace("(", "").replace(")", "")

class VRAMManager:
    @staticmethod
    def cleanup():
        """Aggressively clears VRAM."""
        print("  [Memory] Running garbage collection...")
        gc.collect()
        try:
            import torch
            if torch.cuda.is_available():
                torch.cuda.empty_cache()
                print(f"  [Memory] CUDA cache cleared. Allocated: {torch.cuda.memory_allocated() / 1024**2:.2f} MB")
        except ImportError:
            pass

class WhisperTranscriber:
    def __init__(self, model_size: str = "large-v3", device: str = "auto", compute_type: str = "float16"):
        self.model_size = model_size
        self.device = device
        self.compute_type = compute_type
        self.model = None

    def load(self):
        if self.model is not None:
            return
        
        print(f"\n[Whisper] Loading model '{self.model_size}'...")
        try:
            from faster_whisper import WhisperModel
            self.model = WhisperModel(self.model_size, device=self.device, compute_type=self.compute_type)
            print("[Whisper] Model loaded successfully.")
        except Exception as e:
            print(f"[Whisper] Error loading model: {e}")
            print("[Whisper] Trying fallback to int8/cpu if needed...")
            raise e

    def transcribe(self, audio_path: Path, language: Optional[str] = None) -> Dict[str, Any]:
        if not self.model:
            self.load()
        
        print(f"  [Whisper] Transcribing '{audio_path.name}'...")
        segments, info = self.model.transcribe(
            str(audio_path),
            language=language,
            beam_size=5
        )

        results = []
        full_text = []
        
        print(f"  [Whisper] Detected language: {info.language} (probability: {info.language_probability:.2f})")
        
        for segment in segments:
            print(".", end="", flush=True)
            results.append({
                "start": segment.start,
                "end": segment.end,
                "text": segment.text
            })
            full_text.append(segment.text)
        
        print(" Done.")
        return {
            "text": "".join(full_text),
            "segments": results,
            "language": info.language
        }

    def close(self):
        if self.model:
            print("[Whisper] Unloading model to free VRAM...")
            del self.model
            self.model = None
            VRAMManager.cleanup()

class OllamaOrganizer:
    def __init__(self, model: str = "llama3.1:8b"):
        self.model = model

    def check_connection(self):
        try:
            req = urllib.request.Request("http://localhost:11434")
            with urllib.request.urlopen(req) as response:
                if response.status == 200:
                    return True
        except Exception:
            return False
        return False

    def ensure_model(self):
        try:
            # Check if model exists in `ollama list`
            res = subprocess.run(["ollama", "list"], capture_output=True, text=True)
            if self.model not in res.stdout:
                print(f"[Ollama] Model '{self.model}' not found in local list.")
                print(f"         Available models:\n{res.stdout}")
                print(f"         Pulling '{self.model}' (this may take a while)...")
                subprocess.run(["ollama", "pull", self.model], check=True)
            else:
                print(f"[Ollama] Model '{self.model}' is ready.")
        except FileNotFoundError:
            print("[Ollama] 'ollama' command not found in PATH. Please install Ollama.")
            sys.exit(1)
        except subprocess.CalledProcessError as e:
            print(f"[Ollama] Failed to pull model: {e}")

    def organize(self, raw_text: str) -> str:
        # Prompt optimization: Detailed summary with structure
        prompt = (
            "Atue como um editor e analista de transcrições profissional. "
            "Sua tarefa é ler a transcrição abaixo e criar uma SÍNTESE DETALHADA E ORGANIZADA. "
            "Siga estas instruções:\n"
            "1. Escreva um ou dois parágrafos introdutórios contextualizando o tema geral da conversa/reunião.\n"
            "2. Organize o conteúdo em SEÇÕES TEMÁTICAS com títulos claros. Para cada seção:\n"
            "   - Explique os pontos discutidos em detalhes\n"
            "   - Inclua citações relevantes do texto original entre aspas quando apropriado\n"
            "3. Se houver decisões, ações ou conclusões, destaque-as em uma seção final.\n"
            "4. Mantenha um tom profissional mas acessível. Seja detalhado, não resuma demais.\n\n"
            f"Texto para análise:\n{raw_text}\n\n"
            "SÍNTESE DETALHADA:"
        )

        data = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }

        try:
            req = urllib.request.Request(
                OLLAMA_API_URL, 
                data=json.dumps(data).encode('utf-8'),
                headers={'Content-Type': 'application/json'}
            )
            with urllib.request.urlopen(req) as response:
                result = json.loads(response.read().decode('utf-8'))
                return result.get("response", "")
        except urllib.error.HTTPError as e:
            print(f"  [Ollama] HTTP Error {e.code}: {e.reason}")
            try:
                print(f"  [Ollama] Response body: {e.read().decode('utf-8')}")
            except:
                pass
            return raw_text
            print(f"  [Ollama] Unexpected Error organizing text: {e}")
            return raw_text

def format_verbatim_text(text: str, max_chars: int = 600) -> str:
    """Formats raw text into paragraphs for better readability.
    
    Breaks paragraphs by:
    1. Sentence endings (. ? !)
    2. Character count (max ~600 chars per paragraph)
    """
    text = text.strip()
    if not text:
        return ""
    
    paragraphs = []
    current_para = []
    current_len = 0
    
    # Split by sentence endings, keeping the punctuation
    sentences = re.split(r'(?<=[.!?])\s+', text)
    
    for sentence in sentences:
        if not sentence:
            continue
        
        sentence_len = len(sentence)
        
        # Check if adding this sentence would exceed max_chars
        # or if we already have 4+ sentences
        if current_para and (current_len + sentence_len > max_chars or len(current_para) >= 4):
            paragraphs.append(" ".join(current_para))
            current_para = []
            current_len = 0
        
        current_para.append(sentence)
        current_len += sentence_len + 1  # +1 for space
    
    # Don't forget the last paragraph
    if current_para:
        paragraphs.append(" ".join(current_para))
    
    # If we still have very few paragraphs, force split by character count
    if len(paragraphs) <= 2 and len(text) > max_chars * 2:
        # Fallback: split the original text by character count
        paragraphs = []
        words = text.split()
        current_para = []
        current_len = 0
        
        for word in words:
            word_len = len(word)
            if current_len + word_len > max_chars:
                if current_para:
                    paragraphs.append(" ".join(current_para))
                current_para = [word]
                current_len = word_len
            else:
                current_para.append(word)
                current_len += word_len + 1
        
        if current_para:
            paragraphs.append(" ".join(current_para))
    
    return "\n\n".join(paragraphs)

def process_stage_1_transcribe(folder: Path, exts: set, whisper: WhisperTranscriber, force: bool = False):
    print("\n=== STAGE 1: TRANSCRIPTION (Whisper) ===")
    
    all_files = list(folder.rglob("*"))
    audio_files = [p for p in all_files if p.is_file() and p.suffix.lower() in exts]
    
    if not audio_files:
        print("No audio files found.")
        return

    raw_dir = folder / "transcripts" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    
    for idx, audio_path in enumerate(sorted(audio_files), 1):
        safe_base = safe_name(audio_path)
        raw_txt_path = raw_dir / f"{safe_base}.txt"
        
        if raw_txt_path.exists() and not force:
            print(f"[{idx}/{len(audio_files)}] Skipping '{audio_path.name}' (already transcribed).")
            continue
            
        print(f"[{idx}/{len(audio_files)}] Processing '{audio_path.name}'...")
        
        try:
            result = whisper.transcribe(audio_path)
            raw_txt_path.write_text(result["text"], encoding="utf-8")
            (raw_dir / f"{safe_base}.json").write_text(
                json.dumps(result, ensure_ascii=False, indent=2), 
                encoding="utf-8"
            )
        except Exception as e:
            print(f"  [!] Failed to transcribe {audio_path.name}: {e}")

    print("Stage 1 execution finished.")

def process_stage_2_organize(folder: Path, organizer: OllamaOrganizer, force: bool = False):
    print("\n=== STAGE 2: ORGANIZATION (Ollama) ===")
    
    raw_dir = folder / "transcripts" / "raw"
    if not raw_dir.exists():
        print("No raw transcripts found (transcripts/raw). Run transcription first.")
        return

    organized_dir = folder / "transcripts" / "organized"
    organized_dir.mkdir(parents=True, exist_ok=True)
    
    txt_files = sorted(list(raw_dir.glob("*.txt")))
    
    for idx, raw_path in enumerate(txt_files, 1):
        base_name = raw_path.stem
        final_txt_path = organized_dir / f"{base_name}_organized.txt"
        final_md_path = organized_dir / f"{base_name}.md"
        
        if final_txt_path.exists() and not force:
            print(f"[{idx}/{len(txt_files)}] Skipping '{raw_path.name}' (already organized).")
            continue
            
        print(f"[{idx}/{len(txt_files)}] Organizing '{raw_path.name}'...")
        
        raw_content = raw_path.read_text(encoding="utf-8")
        if not raw_content.strip():
            print("  [!] Skip: File is empty.")
            continue
            
        # 1. Generate Summary
        summary_text = organizer.organize(raw_content)
        
        # 2. Format Verbatim
        verbatim_text = format_verbatim_text(raw_content)
        
        # 3. Combine
        final_content = (
            "==================================================\n"
            "1. RESUMO E PONTOS CHAVE (IA)\n"
            "==================================================\n"
            f"{summary_text}\n\n"
            "==================================================\n"
            "2. TRANSCRIÇÃO COMPLETA (VERBATIM)\n"
            "==================================================\n"
            f"{verbatim_text}\n"
        )
        
        final_txt_path.write_text(final_content, encoding="utf-8")
        
        md_content = f"# Transcrição: {base_name}\n\n{final_content}\n"
        final_md_path.write_text(md_content, encoding="utf-8")

    print("Stage 2 execution finished.")
    
    combined_path = folder / "transcripts" / "TRANSCRICAO_ORGANIZADA_FINAL.txt"
    print(f"\nGenerating combined report: {combined_path}")
    with combined_path.open("w", encoding="utf-8") as outfile:
        outfile.write("RELATÓRIO DE TRANSCRIÇÃO - AUTOMATIZADO\n")
        outfile.write("="*50 + "\n\n")
        
        for txt_file in sorted(organized_dir.glob("*_organized.txt")):
            original_name = txt_file.name.replace("_organized.txt", "")
            content = txt_file.read_text(encoding="utf-8")
            
            outfile.write(f"\n[INÍCIO DO ÁUDIO: {original_name}]\n")
            outfile.write(content + "\n")
            outfile.write(f"[FIM DO ÁUDIO: {original_name}]\n")
            outfile.write("-" * 30 + "\n")
            outfile.write("-" * 30 + "\n")

    print(f"✅ Full Process Complete. Combined file created at: {combined_path}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder", help="Target folder with audio files")
    ap.add_argument("--model-whisper", default="large-v3", help="Whisper model size (small, medium, large-v3)")
    ap.add_argument("--model-ollama", default="llama3.1:8b", help="Ollama model name (e.g., llama3.1:8b)")
    ap.add_argument("--force", action="store_true", help="Force re-processing of existing files")
    ap.add_argument("--skip-transcribe", action="store_true", help="Skip directly to Stage 2 (Organization)")
    ap.add_argument("--cpu-only", action="store_true", help="Force CPU for Whisper (not recommended)")
    args = ap.parse_args()

    folder = Path(args.folder).resolve()
    if not folder.exists():
        print(f"Error: Folder '{folder}' does not exist.")
        return

    exts = AUDIO_EXTS_DEFAULT

    # --- Phase 1: Transcribe ---
    if not args.skip_transcribe:
        device = "cpu" if args.cpu_only else "auto"
        
        whisper = WhisperTranscriber(model_size=args.model_whisper, device=device)
        try:
            process_stage_1_transcribe(folder, exts, whisper, force=args.force)
        finally:
            whisper.close()
            VRAMManager.cleanup()

    # --- Phase 2: Organize ---
    organizer = OllamaOrganizer(model=args.model_ollama)
    if not organizer.check_connection():
        print("\n[!] Could not connect to Ollama at localhost:11434.")
        print("Please ensure 'ollama serve' is running in a separate terminal.")
    else:
        organizer.ensure_model()
        process_stage_2_organize(folder, organizer, force=args.force)

if __name__ == "__main__":
    main()

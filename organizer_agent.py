import os
import shutil
import json
from google import genai
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

TARGET_FOLDER = "messy_folder"

def list_files(folder):
    """Step 1: See what's in the folder"""
    return [f for f in os.listdir(folder) if os.path.isfile(os.path.join(folder, f))]

def ask_llm_to_categorize(files):
    """Step 2: Ask the LLM to decide categories"""
    prompt = f"""
You are a file organizing assistant.
Given this list of filenames, assign each one a single category folder name
from this list: Images, Documents, Videos, Audio, Archives, Code, Others.

Return ONLY valid JSON in this exact format, nothing else:
{{"filename1.ext": "CategoryName", "filename2.ext": "CategoryName"}}

Files:
{files}
"""
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    text = response.text.strip()

    # Clean up if the model wraps it in markdown code fences
    if text.startswith("```"):
        text = text.strip("`")
        text = text.replace("json", "", 1).strip()

    return json.loads(text)

def organize_files(folder, categorization):
    """Step 3: Actually move the files"""
    report = []
    for filename, category in categorization.items():
        src = os.path.join(folder, filename)
        if not os.path.exists(src):
            continue

        dest_folder = os.path.join(folder, category)
        os.makedirs(dest_folder, exist_ok=True)

        dest = os.path.join(dest_folder, filename)
        shutil.move(src, dest)
        report.append(f"Moved '{filename}' -> {category}/")

    return report

def run_agent(dry_run=True):
    print("Scanning folder...")
    files = list_files(TARGET_FOLDER)

    if not files:
        print("No files found to organize.")
        return

    print(f"Found {len(files)} files: {files}")

    print("Asking LLM to categorize...")
    categorization = ask_llm_to_categorize(files)
    print("Decided categories:", categorization)

    if dry_run:
        print("\nDRY RUN -- no files will be moved yet:")
        for f, cat in categorization.items():
            print(f"  {f} -> {cat}/")
        confirm = input("\nProceed with actual move? (y/n): ")
        if confirm.lower() != "y":
            print("Cancelled.")
            return

    print("Organizing files...")
    report = organize_files(TARGET_FOLDER, categorization)

    print("\nDone! Report:")
    for line in report:
        print(" -", line)

if __name__ == "__main__":
    run_agent(dry_run=True)
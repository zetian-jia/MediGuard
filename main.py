import argparse
import sys
from core.parser import TextParser
from core.validators import PatientInfo
from core.timeline import TimelineBuilder
from core.llm_local import LocalLLMAgent
from datetime import datetime

def main():
    parser = argparse.ArgumentParser(description="MediGuard: Medical Documentation Integrity Guard")
    parser.add_argument('input_file', help="Path to input text file")
    parser.add_argument('--use-llm', action='store_true', help="Enable local LLM analysis")
    
    args = parser.parse_args()
    
    try:
        with open(args.input_file, 'r', encoding='utf-8') as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Error: File '{args.input_file}' not found.")
        sys.exit(1)

    print(f"Processing {args.input_file}...")
    
    # 1. Parse Text
    text_parser = TextParser(text)
    cleaned_text = text_parser.clean_text()
    sections = text_parser.parse_sections()
    print("Sections found:", list(sections.keys()))
    
    # 2. Validation (Mock data for demonstration as parsing real data from raw text needs regex)
    print("\nRunning Validations...")
    try:
        # In a real app, we would extract these fields from 'cleaned_text' using regex
        # Here we mock it to demonstrate Pydantic validation
        patient_data = {
            "name": "John Doe",
            "age": 45,
            "gender": "Male",
            "admission_date": datetime(2023, 10, 1, 10, 0),
            "discharge_date": datetime(2023, 10, 5, 14, 0)
        }
        patient = PatientInfo(**patient_data)
        print("Patient Info Validated:", patient)
    except Exception as e:
        print("Validation Error:", e)

    # 3. Timeline Check
    print("\nChecking Timeline...")
    events = [
        {'date': datetime(2023, 10, 1, 10, 0), 'description': "Admission"},
        {'date': datetime(2023, 10, 2, 15, 0), 'description': "Surgery"},
        {'date': datetime(2023, 10, 5, 14, 0), 'description': "Discharge"}
    ]
    timeline = TimelineBuilder(events)
    print(timeline.build_timeline_string())
    issues = timeline.check_chronology()
    if issues:
        print("Timeline Issues Found:", issues)
    else:
        print("Timeline seems chronological.")

    # 4. LLM Analysis (Optional)
    if args.use_llm:
        print("\nRunning Local LLM Analysis...")
        agent = LocalLLMAgent()
        analysis = agent.analyze_text(cleaned_text)
        print("LLM Report:\n", analysis)

if __name__ == "__main__":
    main()

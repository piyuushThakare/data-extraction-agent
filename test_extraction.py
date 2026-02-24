from agents.extraction_agent import ExtractionAgent

with open("ocr_output.txt", "r", encoding="utf-8") as f:
    text = f.read()

agent = ExtractionAgent()
data = agent.extract_details(text)

print("\nExtracted Data:\n")
print(data)

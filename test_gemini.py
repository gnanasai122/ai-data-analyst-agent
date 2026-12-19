from src.analyst_agent import ask_gemini

print("Testing Gemini API connection...")

response = ask_gemini(
    "Explain what a Data Analyst Agent does in 3 sentences."
)

print("\nGEMINI RESPONSE:")
print(response)

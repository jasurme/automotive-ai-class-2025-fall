import google.generativeai as genai

genai.configure(api_key='AIzaSyCWcKB572P9vsO3JzVws9m7-qQrnbtnyPI')

try:
    # List models to verify API key (doesn't use generation quota)
    models = list(genai.list_models())
    print("✓ API key is valid!")
    print(f"Available models: {len(models)} found")
except Exception as e:
    print(f"✗ API key check failed: {e}")

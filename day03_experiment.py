import time
from studybuddy.llm import get_llm

models = {
    "Groq Large (gpt-oss-120b)": get_llm(provider="groq", model="openai/gpt-oss-120b"),
    "Groq Small (gpt-oss-20b)": get_llm(provider="groq", model="openai/gpt-oss-20b"),
    "Ollama Local (llama3.2)": get_llm(provider="ollama", model="llama3.2"),
}

prompts = [
    "What is generative AI? Answer in one line.",
    "Explain overfitting in machine learning using a simple everyday analogy in 2-3 sentences.",
    "Give 3 bullet points comparing Python lists and tuples for a beginner.",
]

for prompt in prompts:
    print(f"\n{'='*60}\nPROMPT: {prompt}\n{'='*60}")
    for name, llm in models.items():
        start = time.time()
        response = llm.invoke(prompt).content.strip()
        elapsed = time.time() - start
        print(f"\n[{name}] ({elapsed:.2f}s):\n{response}")
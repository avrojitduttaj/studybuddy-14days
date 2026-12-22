from studybuddy.llm import get_llm

QUESTION = "Explain what an LLM is in 3 short lines."

PERSONAS = {
    "Patient Teacher": "You are a patient teacher for absolute beginners.",
    "Strict Examiner": "You are a strict university examiner grading oral vivas. Be blunt, precise, and unimpressed by vague answers.",
    "Cricket Friend": "You are a funny friend who explains every tech concept using Indian cricket analogies.",
}

print("=== PART A: THREE SYSTEM MESSAGES (temperature=0.3) ===\n")
llm_default = get_llm(temperature=0.3)

for name, system_msg in PERSONAS.items():
    reply = llm_default.invoke([
        ("system", system_msg),
        ("human", QUESTION),
    ])
    print(f"--- {name} ---")
    print(reply.content, "\n")

print("=== PART B: TEMPERATURE 0 vs 1 (Cricket Friend) ===\n")
for temp in (0, 1):
    llm_temp = get_llm(temperature=temp)
    print(f"--- temperature={temp} ---")
    for run in (1, 2):
        reply = llm_temp.invoke([
            ("system", PERSONAS["Cricket Friend"]),
            ("human", QUESTION),
        ])
        print(f"[Run {run}] {reply.content}\n")
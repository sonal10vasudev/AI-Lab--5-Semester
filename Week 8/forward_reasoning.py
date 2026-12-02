
# Forward Reasoning in First Order Logic

knowledge_base = [
    ("fact", "Human", "Socrates"),
    ("fact", "Human", "Plato"),

    ("rule", "Human", "Mortal")
]

query = input("Enter query (example: Mortal Socrates): ").split()

known_facts = []

# Store initial facts
for item in knowledge_base:
    if item[0] == "fact":
        known_facts.append((item[1], item[2]))

# Apply rules
for item in knowledge_base:
    if item[0] == "rule":
        condition = item[1]
        conclusion = item[2]

        for fact in known_facts.copy():
            if fact[0] == condition:
                new_fact = (conclusion, fact[1])

                if new_fact not in known_facts:
                    known_facts.append(new_fact)

print("\nKnowledge Base:")
for fact in known_facts:
    print(fact[0], fact[1])

# Check query
if len(query) == 2 and (query[0], query[1]) in known_facts:
    print("\nQuery proved using Forward Reasoning")
else:
    print("\nQuery cannot be proved")

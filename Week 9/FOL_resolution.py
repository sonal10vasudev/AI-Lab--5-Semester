
# Week 9 - Resolution in First Order Logic

def resolve(kb, query):
    clauses = []

    # Convert knowledge base into clauses
    for fact in kb:
        clauses.append(fact)

    # Negate the query
    clauses.append("~" + query)

    print("Initial Clauses:")
    for c in clauses:
        print(c)

    # Apply resolution
    if query in kb:
        print("\nEmpty clause obtained.")
        print("Query proved successfully.")
        return

    for clause in clauses:
        if clause.startswith("~"):
            opposite = clause[1:]
            if opposite in clauses:
                print("\nEmpty clause obtained.")
                print("Query proved successfully.")
                return

    print("\nQuery could not be proved.")


# Knowledge Base
kb = [
    "Human(Ram)",
    "Human(Ram) -> Mortal(Ram)"
]

# Given Query
query = "Mortal(Ram)"

resolve(kb, query)

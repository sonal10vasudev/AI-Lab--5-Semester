
# Week 6 - Propositional Logic and Entailment

import itertools


def evaluate(expression, values):
    return eval(expression, {"__builtins__": {}}, values)


def check_entailment(kb, query, symbols):

    entails = True

    print("\nTruth Table:")
    print(" | ".join(symbols), "| KB | Query")

    for combination in itertools.product([False, True], repeat=len(symbols)):

        values = dict(zip(symbols, combination))

        kb_result = all(evaluate(statement, values) for statement in kb)
        query_result = evaluate(query, values)

        row = []
        for symbol in symbols:
            row.append("T" if values[symbol] else "F")

        print(" | ".join(row), "|",
              "T" if kb_result else "F", "|",
              "T" if query_result else "F")

        if kb_result and not query_result:
            entails = False

    return entails


def main():

    kb = []

    n = int(input("Enter number of statements in Knowledge Base: "))

    print("\nEnter propositions using and, or, not.")
    print("Example: P and Q")

    for i in range(n):
        statement = input("Enter statement " + str(i + 1) + ": ")
        kb.append(statement)

    query = input("\nEnter query: ")

    symbols = input(
        "Enter proposition symbols separated by spaces: "
    ).split()

    result = check_entailment(kb, query, symbols)

    print("\nKnowledge Base:", kb)
    print("Query:", query)

    if result:
        print("The Knowledge Base entails the query.")
    else:
        print("The Knowledge Base does not entail the query.")


if __name__ == "__main__":
    main()

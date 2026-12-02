
def is_variable(x):
    return isinstance(x, str) and x.islower()


def unify(x, y, substitution):
    if x == y:
        return substitution

    if isinstance(x, list) and isinstance(y, list):
        if len(x) != len(y):
            return None

        for i in range(len(x)):
            substitution = unify(x[i], y[i], substitution)

            if substitution is None:
                return None

        return substitution

    if is_variable(x):
        substitution[x] = y
        return substitution

    if is_variable(y):
        substitution[y] = x
        return substitution

    return None


print("Unification in First Order Logic")

expr1 = input("Enter first expression (example: P(x, a)): ")
expr2 = input("Enter second expression (example: P(b, a)): ")

parts1 = expr1.replace("(", " ").replace(")", " ").replace(",", " ").split()
parts2 = expr2.replace("(", " ").replace(")", " ").replace(",", " ").split()

if len(parts1) != len(parts2) or parts1[0] != parts2[0]:
    print("Unification is not possible")

else:
    substitution = {}
    result = unify(parts1[1:], parts2[1:], substitution)

    if result is None:
        print("Unification is not possible")
    else:
        print("Unification is possible")
        print("Substitution:", result)

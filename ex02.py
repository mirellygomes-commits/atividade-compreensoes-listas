def descendentes(a):

    if a[1] == []:
        return []

    return [nome for nome, _ in a[1]] + \
           [nome
            for filho in a[1]
            for nome in descendentes(filho)]


arv = (
    "Maria",
    [
        ("Joana", [
            ("Lucio", []),
            ("João", [])
        ]),
        ("Pedro", []),
        ("Patricia", [
            ("Marina", [
                ("Marcelo", []),
                ("Tomás", [])
            ])
        ]),
        ("Marcos", [])
    ]
)

print(descendentes(arv))
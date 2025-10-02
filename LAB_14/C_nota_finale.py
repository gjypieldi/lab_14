def llogarit_noten(p1: float, p2: float, provim: float) -> tuple:
    """
    Kthen (mes, etiketa):
    mes = round(p1*0.3 + p2*0.3 + provim*0.4, 2)
    etiketa: <5 'Dobët', 5–6.9 'Mjaftueshëm', 7–8.9 'Mirë', 9–10 'Shkëlqyeshëm'
    Jashtë [0,10] → (-1, 'Jashtë intervalit')
    """
    if not (0 <= p1 <= 10 and 0 <= p2 <= 10 and 0 <= provim <= 10):
        return (-1, 'Jashtë intervalit')

    mes = round(p1 * 0.3 + p2 * 0.3 + provim * 0.4, 2)

    if mes < 5:
        etiketa = 'Dobët'
    elif mes < 7:
        etiketa = 'Mjaftueshëm'
    elif mes < 9:
        etiketa = 'Mirë'
    else:
        etiketa = 'Shkëlqyeshëm'

    return (mes, etiketa)


if __name__ == "__main__":
    try:
        p1 = float(input("p1: "))
        p2 = float(input("p2: "))
        provim = float(input("provim: "))
        mes, etiketa = llogarit_noten(p1, p2, provim)

        if mes == -1:
            print("Gabim: Nota jashtë intervalit [0,10].")
        else:
            print(f"Mes: {mes}")
            print(f"Etiketa: {etiketa}")
    except ValueError:
        print("Gabim: Ju lutem jepni vlera numerike.")

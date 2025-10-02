def llogarit_perqindjen(pjesa: float, teresia: float) -> float:
    """
    Kthen (pjesa/teresia)*100.
    Nëse teresia <= 0 ose pjesa < 0 → kthen -1 (sinjal gabimi).
    """
    if teresia <= 0 or pjesa < 0:
        return -1
    return (pjesa / teresia) * 100

def main():
    try:
        pjesa = float(input("Pjesa: "))
        teresia = float(input("Teresia: "))
        perqindja = llogarit_perqindjen(pjesa, teresia)

        if perqindja == -1:
            print("Të dhëna të pavlefshme")
        else:
            print(f"Perqindja: {perqindja:.2f}%")
    except ValueError:
        print("Ju lutem jepni vlera numerike.")

if __name__ == "__main__":
    main()

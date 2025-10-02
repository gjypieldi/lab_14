def format_numrin(vlera: float, shifra: int = 2, monedha: str = "Lek") -> str:
    """
    Kthen tekst me ndarës mijësheve dhe 'shifra' decimale, p.sh.
    "1,234.50 Lek".
    shifra ∈ [0,4]; jashtë → kthe -1 (si tekst: "-1").
    """
    if shifra < 0 or shifra > 4:
        return "-1"

    format_str = f"{{:,.{shifra}f}} {monedha}"
    return format_str.format(vlera)


if __name__ == "__main__":
    try:
        shuma_input = input("Shuma: ")
        shuma = float(shuma_input)

        shifra_input = input("Shifra decimale (Enter për parazgjedhje): ")
        monedha_input = input("Monedha (Enter për parazgjedhje): ")


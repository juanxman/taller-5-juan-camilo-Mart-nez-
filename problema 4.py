videoteca = [
    ["Inception", 2010, 8.8, "Sci-Fi"],
    ["Interstellar", 2014, 8.6, "Sci-Fi"],
    ["The Batman", 2022, 7.8, "Acción"],
    ["Spider-Man: No Way Home", 2021, 8.2, "Acción"],
    ["Pulp Fiction", 1994, 8.9, "Crimen"],
    ["Dune: Part Two", 2024, 8.6, "Sci-Fi"],
    ["Gladiator", 2000, 8.5, "Acción"],
    ["Oppenheimer", 2023, 8.4, "Drama"]
]

def contar_titulos_populares_recientes(matriz_videos, umbral_calificacion, ano_limite):
    contador = 0
    for pelicula in matriz_videos:
        if pelicula[2] >= umbral_calificacion and pelicula[1] >= ano_limite:
            contador += 1
    return contador

if __name__ == "__main__":
    umbral_Y = float(input("Calificación mínima: "))
    ano_corte = int(input("Año límite: "))
    total = contar_titulos_populares_recientes(videoteca, umbral_Y, ano_corte)
    print("Total de títulos que cumplen:", total)
      
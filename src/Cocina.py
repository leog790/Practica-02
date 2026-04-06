def competencia(rounds):
    resultados = {}

    for ronda in rounds:

        theme = ronda['theme']
        scores = ronda['scores']
        ronda_scores = {}

        for cocinero, jurado in scores.items():

            total = sum(jurado.values())
            ronda_scores[cocinero] = total

            if cocinero not in resultados:
                resultados[cocinero] = {
                    'total': 0,
                    'gano': 0,
                    'mejor': 0,
                    'rondas': 0
                }

            resultados[cocinero]['total'] += total
            resultados[cocinero]['rondas'] += 1

            if total > resultados[cocinero]['mejor']:
                resultados[cocinero]['mejor'] = total

        ganador = max(ronda_scores, key=ronda_scores.get)
        resultados[ganador]['gano'] += 1

        print(f"\nRonda - {theme}")
        print(f"Ganador: {ganador} ({ronda_scores[ganador]} pts)")

        ranking = sorted(resultados.items(), key=lambda x: x[1]['total'], reverse=True)

        print("Tabla parcial:")
        for cocinero, data in ranking:
            print(cocinero, data['total'])

    print("\nTabla final:")
    print("Cocinero        Puntaje   Rondas ganadas   Mejor ronda   Promedio")
    print("-"*65)

    ranking = sorted(resultados.items(), key=lambda x: x[1]['total'], reverse=True)

    for cocinero, data in ranking:
        promedio = data['total'] / data['rondas']
    
        print(f"{cocinero:<15} {data['total']:<9} {data['gano']:<15} {data['mejor']:<12} {promedio:.1f}")
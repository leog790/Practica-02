rounds = [
{
'theme': 'Entrada',
'scores': {
'Valentina': {'judge_1': 8, 'judge_2': 7,
'judge_3': 9},
'Mateo': {'judge_1': 7, 'judge_2': 8,
'judge_3': 7},
'Camila': {'judge_1': 9, 'judge_2': 9,
'judge_3': 8},
'Santiago': {'judge_1': 6, 'judge_2': 7,
'judge_3': 6},
'Lucía': {'judge_1': 8, 'judge_2': 8,
'judge_3': 8},
}
},
{
'theme': 'Plato principal',
'scores': {
'Valentina': {'judge_1': 9, 'judge_2': 9,
'judge_3': 8},
'Mateo': {'judge_1': 8, 'judge_2': 7,
'judge_3': 9},
'Camila': {'judge_1': 7, 'judge_2': 6,
'judge_3': 7},
'Santiago': {'judge_1': 9, 'judge_2': 8,
'judge_3': 8},
'Lucía': {'judge_1': 7, 'judge_2': 8,
'judge_3': 7},
}
},
{
'theme': 'Postre',
'scores': {
'Valentina': {'judge_1': 7, 'judge_2': 8,
'judge_3': 7},
'Mateo': {'judge_1': 9, 'judge_2': 9,
'judge_3': 8},
'Camila': {'judge_1': 8, 'judge_2': 7,
'judge_3': 9},
'Santiago': {'judge_1': 7, 'judge_2': 7,
'judge_3': 6},
'Lucía': {'judge_1': 9, 'judge_2': 9,
'judge_3': 9},
}
},
{
'theme': 'Cocina internacional',
'scores': {
'Valentina': {'judge_1': 8, 'judge_2': 9,
'judge_3': 9},
'Mateo': {'judge_1': 7, 'judge_2': 6,
'judge_3': 7},
'Camila': {'judge_1': 9, 'judge_2': 8,
'judge_3': 8},
'Santiago': {'judge_1': 8, 'judge_2': 9,
'judge_3': 7},
'Lucía': {'judge_1': 7, 'judge_2': 7,
'judge_3': 8},
}
},
{
'theme': 'Final libre',
'scores': {
'Valentina': {'judge_1': 9, 'judge_2': 8,
'judge_3': 9},
'Mateo': {'judge_1': 8, 'judge_2': 9,
'judge_3': 8},
'Camila': {'judge_1': 7, 'judge_2': 7,
'judge_3': 7},
'Santiago': {'judge_1': 9, 'judge_2': 9,
'judge_3': 9},
'Lucía': {'judge_1': 8, 'judge_2': 8,
'judge_3': 7},
}
}
]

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
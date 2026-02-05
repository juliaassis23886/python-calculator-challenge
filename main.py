
def calculadora(num1, num2, operacao):
    """
    Função calculadora que realiza operações básicas entre dois números.
    1. Soma
    2. Subtração
    3. Multiplicação
    4. Divisão
    Retorna o resultado da operação ou 0 caso a operação não exista.
    """
    if operacao == 1:
        return num1 + num2
    elif operacao == 2:
        return num1 - num2
    elif operacao == 3:
        return num1 * num2
    elif operacao == 4:
        # Verificação básica para evitar divisão por zero, embora o requisito peça 0 para operação inexistente
        if num2 != 0:
            return num1 / num2
        else:
            return "Erro: Divisão por zero"
    else:
        return 0

# Exemplos de uso:
if __name__ == "__main__":
    print("Resultado Soma (10, 5, 1):", calculadora(10, 5, 1))
    print("Resultado Subtração (10, 5, 2):", calculadora(10, 5, 2))
    print("Resultado Multiplicação (10, 5, 3):", calculadora(10, 5, 3))
    print("Resultado Divisão (10, 5, 4):", calculadora(10, 5, 4))
    print("Resultado Operação Inexistente (10, 5, 9):", calculadora(10, 5, 9))

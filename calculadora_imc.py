# Definindo a string com as referências no formato ABNT
REFERENCIAS_ABNT = """
Fontes:

ORGANIZAÇÃO MUNDIAL DA SAÚDE. Obesity: preventing and managing the global epidemic. Report of a WHO consultation. Geneva: World Health Organization, 2000. (WHO Technical Report Series, n. 894).

WORLD HEALTH ORGANIZATION. Physical status: the use and interpretation of anthropometry. Report of a WHO Expert Committee. Geneva: WHO, 1995. (WHO Technical Report Series, n. 854).
"""

def calcular_imc(peso, altura):
    """
    Calcula o Índice de Massa Corporal (IMC).

    Args:
        peso (float): O peso da pessoa em quilogramas (kg).
        altura (float): A altura da pessoa em metros (m).

    Returns:
        float: O valor do IMC calculado.
    """
    if altura <= 0 or peso <= 0:
        return None  # Retorna None se a altura for inválida
    return peso / (altura ** 2)

def classificar_imc(imc):
    """
    Classifica o valor do IMC em categorias de saúde.

    Args:
        imc (float): O valor do IMC.

    Returns:
        str: A classificação do IMC.
    """
    if imc < 18.5:
        return "Abaixo do peso"
    elif 18.5 <= imc < 24.9:
        return "Peso normal"
    elif 25 <= imc < 29.9:
        return "Sobrepeso"
    elif 30 <= imc < 34.9:
        return "Obesidade Grau I"
    elif 35 <= imc < 39.9:
        return "Obesidade Grau II (severa)"
    else:
        return "Obesidade Grau III (mórbida)"

def main():
    """
    Função principal que executa a calculadora de IMC.
    """
    print("--- Calculadora e classificadora de IMC (OMS) ---")

    try:
        # Solicita a entrada do usuário e converte para float
        peso_usuario = float(input("Digite seu peso em kg (ex: 70.5): "))
        altura_usuario = float(input("Digite sua altura em metros (ex: 1.75): "))

        # Calcula o IMC
        imc_calculado = calcular_imc(peso_usuario, altura_usuario)

        if imc_calculado is not None:
            # Classifica o IMC
            classificacao = classificar_imc(imc_calculado)

            # Exibe o resultado formatado
            print("\n-------------------------")
            print(f"Seu IMC é: {imc_calculado:.2f}")
            print(f"Classificação: {classificacao}")
            print("-------------------------")
            
            # Exibe a string com as referências
            print(REFERENCIAS_ABNT)
                    
        else:
            print("\nErro: A altura deve ser um valor positivo. Tente novamente.")

    except ValueError:
        print("\nErro: Por favor, insira apenas números válidos para peso e altura.")
    except Exception as e:
        print(f"\nOcorreu um erro inesperado: {e}")

# Executa o programa principal
if __name__ == "__main__":
    main()
from scipy.stats import binom

n = 1000
p_defeito_A = 1 - 0.999
p_defeito_B = 1 - 0.92

# Exercício 1
# Lote A: chance de ter + de 3 defeitos?
# Uso a cumulativa (cdf) até 3 e pego o complemento (1 - x)
# n=1000, p=0.001
resp1 = 1 - binom.cdf(3, n, p_defeito_A)
print(f"1) Probabilidade de > 3 defeitos (Lote A): {resp1:.5f} ou {resp1*100:.2f}%")

# Exercício 2
# Lote B: chance de ter mais de 70 defeitos?
# Mesma logica, so muda o p=0.08
resp2 = 1 - binom.cdf(70, n, p_defeito_B)
print(f"2) Probabilidade de > 70 defeitos (Lote B): {resp2:.5f} ou {resp2*100:.2f}%")

# EXERCICIO 3
# Parte i: Receber um lote, testar 10 peças e vim 0 defeitos. Qual a chance de ser o A?
prior_A = 0.70
prior_B = 0.30

# Chance de ter 0 defeitos em 10 tentativas
# binom.pmf(k, n, p) -> k sucessos em n tentativas
k = 0
amostra = 10

prob_dado_que_eh_A = binom.pmf(k, amostra, p_defeito_A)
prob_dado_que_eh_B = binom.pmf(k, amostra, p_defeito_B)

# Bayes?
# P(A|Dados) = (P(Dados|A) * P(A)) / P(Total)
prob_total = (prob_dado_que_eh_A * prior_A) + (prob_dado_que_eh_B * prior_B)
posterior_A = (prob_dado_que_eh_A * prior_A) / prob_total

print(f"3 i) Chance de ser o lote A depois do teste: {posterior_A:.5f} ou {posterior_A*100:.2f}%")

# Parte ii: Quantos testes (sem defeito) pra garantir 98%?
target = 0.98
n_testes = 10  # ta começando com 10
prob_atual = posterior_A

while prob_atual < target:
    n_testes += 1
    # recalcula bayes com o novo n
    p_A = binom.pmf(0, n_testes, p_defeito_A)
    p_B = binom.pmf(0, n_testes, p_defeito_B)
    
    numerador = p_A * prior_A
    denominador = (p_A * prior_A) + (p_B * prior_B)
    prob_atual = numerador / denominador

print(f"3 ii) Precisa testar {n_testes} componentes sem defeito pra chegar em 98%.")

# Exercício 4
# Decisao: Devolver (-150 fixo) ou Aceitar (risco de lucro ou prejuizo)?
# Usando a probabilidade ja calculada no item 3i (amostra de 10)

custo_devolver = -150
lucro_bom = 500
prejuizo_ruim = -400

# Valor esperado se aceitar
# EV = (Lucro * chance ser A) + (Prejuizo * chance ser B)
chance_B = 1 - posterior_A
ev_aceitar = (lucro_bom * posterior_A) + (prejuizo_ruim * chance_B)

print("\n--- DECISÃO ---")
print(f"Custo fixo devolver: {custo_devolver}")
print(f"Valor Esperado aceitar: {ev_aceitar:.2f}")

if ev_aceitar > custo_devolver:
    print("RESPOSTA: Vale a pena ACEITAR o lote.")
else:
    print("RESPOSTA: Melhor DEVOLVER o lote.")
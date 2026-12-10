# =======================================================================
# CALCULADORA DE PRAZOS PROCESSUAIS (CPC) — TJCE e JFCE
# Dias úteis (art. 219), exclui o dia do começo e inclui o do
# vencimento (art. 224), feriados nacionais, feriados e pontos
# facultativos de cada tribunal, e suspensão de 20/12 a 20/01 (art. 220).
# =======================================================================

# 1. IMPORTS
from datetime import date, datetime, timedelta


# 2. DADOS FIXOS
# Feriados nacionais (dia, mês), válidos para todos os tribunais e anos
FERIADOS_NACIONAIS = [
    (1, 1),     # Confraternização Universal
    (21, 4),    # Tiradentes
    (1, 5),     # Dia do Trabalho
    (7, 9),     # Independência do Brasil
    (12, 10),   # Nossa Senhora Aparecida
    (2, 11),    # Finados
    (15, 11),   # Proclamação da República
    (20, 11),   # Dia Nacional de Zumbi e da Consciência Negra
    (25, 12),   # Natal
]

# Dados de cada tribunal:
#   "fixos":  (dia, mês) que se repetem todo ano
#   "moveis": distância em dias até a Páscoa (negativo = antes)
#   "extras": datas avulsas de um ano específico (portarias pontuais)
TRIBUNAIS = {
    "TJCE": {
        "nome": "Tribunal de Justiça do Ceará",
        "fixos": [
            (19, 3),    # São José (ponto facultativo)
            (25, 3),    # Data Magna do Ceará (feriado estadual)
            (8, 12),    # Dia da Justiça
        ],
        "moveis": [
            -48,        # Carnaval (segunda)
            -47,        # Carnaval (terça)
            -46,        # Quarta-feira de Cinzas (sem expediente até 14h)
            -3,         # Quinta-feira Santa
            -2,         # Sexta-feira Santa
            60,         # Corpus Christi
        ],
        "extras": [
            date(2026, 6, 5),     # ponto facultativo após Corpus Christi (Port. 1169/2026)
            date(2026, 10, 30),   # Dia do Servidor transferido de 28/10 (Port. 2428/2026)
            # date(2026, 4, 13),  # aniversário de Fortaleza: SÓ Comarca de Fortaleza (Port. 727/2026)
        ],
    },
    "JFCE": {
        "nome": "Justiça Federal no Ceará (TRF5)",
        "fixos": [
            (11, 8),    # Criação dos Cursos Jurídicos (Lei 5.010/66)
            (28, 10),   # Dia do Servidor Público federal (ponto facultativo)
            (1, 11),    # Dia de Todos os Santos (Lei 5.010/66)
            (8, 12),    # Dia da Justiça
            # (19, 3),  # São José — A CONFIRMAR no calendário da JFCE
            # (25, 3),  # Data Magna do Ceará — A CONFIRMAR no calendário da JFCE
        ],
        "moveis": [
            -48,        # Carnaval (segunda)
            -47,        # Carnaval (terça)
            -46,        # Quarta-feira de Cinzas (ponto facultativo)
            -4,         # Quarta-feira Santa (Lei 5.010/66: quarta a domingo)
            -3,         # Quinta-feira Santa
            -2,         # Sexta-feira Santa
            60,         # Corpus Christi (ponto facultativo)
        ],
        "extras": [],
    },
}

DIAS_SEMANA = ["segunda-feira", "terça-feira", "quarta-feira",
               "quinta-feira", "sexta-feira", "sábado", "domingo"]


# 3. FUNÇÕES
def calcular_pascoa(ano):
    """Retorna o Domingo de Páscoa (algoritmo de Meeus/Jones/Butcher)."""
    a = ano % 19
    b = ano // 100
    c = ano % 100
    d = b // 4
    e = b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i = c // 4
    k = c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    mes = (h + l - 7 * m + 114) // 31
    dia = ((h + l - 7 * m + 114) % 31) + 1
    return date(ano, mes, dia)


def eh_feriado(data, tribunal):
    """Retorna True se não houver expediente na data, no tribunal informado."""
    dados = TRIBUNAIS[tribunal]
    dia_mes = (data.day, data.month)

    # Feriados nacionais e fixos do tribunal
    if dia_mes in FERIADOS_NACIONAIS or dia_mes in dados["fixos"]:
        return True

    # Datas avulsas (portarias de um ano específico)
    if data in dados["extras"]:
        return True

    # Feriados móveis: calcula cada um a partir da Páscoa do ano
    pascoa = calcular_pascoa(data.year)
    for distancia in dados["moveis"]:
        if data == pascoa + timedelta(days=distancia):
            return True

    return False


def em_recesso(data):
    """Suspensão dos prazos de 20/12 a 20/01 (CPC, art. 220)."""
    return (data.month == 12 and data.day >= 20) or (data.month == 1 and data.day <= 20)


def eh_dia_util(data, tribunal):
    """True se a data conta para o prazo nesse tribunal."""
    return data.weekday() < 5 and not eh_feriado(data, tribunal) and not em_recesso(data)


def calcular_vencimento(intimacao, prazo, tribunal):
    """Conta 'prazo' dias úteis a partir do dia seguinte à intimação."""
    data_atual = intimacao
    dias_contados = 0
    while dias_contados < prazo:
        data_atual = data_atual + timedelta(days=1)
        if eh_dia_util(data_atual, tribunal):
            dias_contados += 1
    return data_atual


def ler_data(texto):
    """Aceita dd/mm/aaaa ou ddmmaaaa. Retorna None se for inválida."""
    for formato in ["%d/%m/%Y", "%d%m%Y"]:
        try:
            return datetime.strptime(texto, formato).date()
        except ValueError:
            pass
    return None


# 4. PROGRAMA PRINCIPAL
def main():
    # Escolha do tribunal; repete até ser uma opção válida
    opcoes = ", ".join(TRIBUNAIS)            # "TJCE, JFCE"
    while True:
        tribunal = input(f"Tribunal ({opcoes}): ").strip().upper()
        if tribunal in TRIBUNAIS:
            break
        print(f"Opção inválida. Escolha entre: {opcoes}.")

    # Data da intimação
    intimacao = ler_data(input("Data da intimação (dd/mm/aaaa): ").strip())
    if intimacao is None:
        print("Data inválida. Por favor, digite no formato dd/mm/aaaa.")
        return

    # Prazo
    while True:
        try:
            prazo = int(input("Prazo em dias: "))
            if prazo > 0:
                break
            print("O prazo deve ser maior que zero.")
        except ValueError:
            print("Entrada inválida. Por favor, digite apenas números.")

    vencimento = calcular_vencimento(intimacao, prazo, tribunal)
    nome_dia = DIAS_SEMANA[vencimento.weekday()]
    print(f"[{TRIBUNAIS[tribunal]['nome']}]")
    print(f"Vencimento (dias úteis): {vencimento.strftime('%d/%m/%Y')} ({nome_dia})")


while True:
    main()
    resposta = input("Deseja calcular outro prazo? (s/n): ")
    if resposta.strip().lower() != "s":
        print("Obrigado por usar a calculadora!")
        break

import random
import time
from datetime import datetime

LIMITE_TEMP_ALTA = 75.0      
LIMITE_TEMP_BAIXA = -10.0     
BATERIA_CRITICA = 20.0       
EFICIENCIA_PAINEL_MIN = 40.0  

modulos_missao = {
    "MOD-01": {"nome": "Suporte de Vida (S生命)", "essencial": True},
    "MOD-02": {"nome": "Comunicação de Longo Alcance", "essencial": True},
    "MOD-03": {"nome": "Laboratório Científico", "essencial": False},
    "MOD-04": {"nome": "Propulsão Auxiliar", "essencial": False},
}

def gerar_dados_simulados():
    """Simula a telemetria recebida dos sensores da nave espacial."""
    energia_gerada = round(random.uniform(15.0, 60.0), 2)  
    energia_consumida = round(random.uniform(25.0, 50.0), 2) 

    eficiencia_solar = round(random.uniform(30.0, 95.0), 2) 
    
    dados = {
        "timestamp": datetime.now().strftime("%H:%M:%S"),
        "temperatura": round(random.uniform(-15.0, 85.0), 2), 
        "bateria_status": round(random.uniform(15.0, 100.0), 2), 
        "sinal_comunicacao": random.choice(["Excelente", "Estável", "Fraco", "Interrompido"]),
        "potencia_gerada": energia_gerada,
        "potencia_consumida": energia_consumida,
        "eficiencia_solar": eficiencia_solar
    }
    return dados

def processar_ia_tomada_decisao(dados):
    """
    Estrutura lógica de IA introdutória (Sistema Especialista Baseado em Regras)
    para automação, eficiência energética e mitigação de riscos.
    """
    alertas = []
    acoes_automatizadas = []
    status_modulos = {k: "OPERACIONAL" for k in modulos_missao.keys()}

    if dados["temperatura"] > LIMITE_TEMP_ALTA:
        alertas.append(f" CRÍTICO: Superaquecimento detectado ({dados['temperatura']}°C)!")
        acoes_automatizadas.append(" ATUADOR: Ativando Sistema de Resfriamento Líquido de Emergência.")
    elif dados["temperatura"] < LIMITE_TEMP_BAIXA:
        alertas.append(f" CRÍTICO: Temperatura congelante detectada ({dados['temperatura']}°C)!")
        acoes_automatizadas.append(" ATUADOR: Ligando aquecedores térmicos internos.")

    balanco_energetico = dados["potencia_gerada"] - dados["potencia_consumida"]
    
    if dados["bateria_status"] < BATERIA_CRITICA:
        alertas.append(f"🚨 ALERTA MÁXIMO: Bateria em nível crítico ({dados['bateria_status']}%).")

        for cod, info in modulos_missao.items():
            if not info["essencial"]:
                status_modulos[cod] = "DESLIGADO EM EMERGÊNCIA"
        acoes_automatizadas.append(" CORTE DE CARGA: Módulos NÃO essenciais foram desativados para preservar o Suporte de Vida.")

    elif balanco_energetico < 0:
        alertas.append(f" AVISO: Déficit Energético de {abs(balanco_energetico):.2f} kW. Consumo maior que a geração.")
        if dados["eficiencia_solar"] < EFICIENCIA_PAINEL_MIN:
            acoes_automatizadas.append(" OTIMIZAÇÃO SOLAR: Rotacionando ângulo dos painéis fotovoltaicos em 180°C para buscar alinhamento estelar óptimo.")

    if dados["sinal_comunicacao"] in ["Fraco", "Interrompido"]:
        alertas.append(f"📡 VULNERABILIDADE: Sinal de comunicação {dados['sinal_comunicacao']}.")
        if dados["sinal_comunicacao"] == "Interrompido":
            acoes_automatizadas.append(" TELEMETRIA: Resetando antenas de banda larga e buscando satélite de retransmissão mais próximo.")

    return alertas, acoes_automatizadas, status_modulos

def exibir_dashboard(dados, alertas, acoes, modulos):
    """Gera uma interface limpa, organizada e escaneável no terminal."""
    print("\n" + "="*70)
    print(f" SISTEMA INTECOSMOS - MONITORAMENTO ENERGÉTICO ESPACIAL | {dados['timestamp']}")
    print("="*70)

    print(f" Temperatura Interna: {dados['temperatura']} °C")
    print(f" Status do Sinal    : {dados['sinal_comunicacao']}")
    print(f" Nível de Bateria   : {dados['bateria_status']}%")
    print(f" Eficiência Painéis : {dados['eficiencia_solar']}%")
    print(f" Potência Gerada    : {dados['potencia_gerada']} kW")
    print(f" Potência Consumida : {dados['potencia_consumida']} kW")

    balanco = dados['potencia_gerada'] - dados['potencia_consumida']
    status_balanco = "🟢 POSITIVO" if balanco >= 0 else "🔴 NEGATIVO"
    print(f" Balanço Energético : {balanco:.2f} kW ({status_balanco})")
    
    print("-"*70)
    print(" STATUS DOS MÓDULOS OPERACIONAIS:")
    for cod, info in modulos_missao.items():
        status = modulos[cod]
        icone = "🟩" if "OPERACIONAL" in status else "🟥"
        print(f"  {icone} [{cod}] {info['nome'].ljust(32)} -> {status}")
        
    print("-"*70)
    print(" STATUS DE ALERTAS DO SISTEMA:")
    if not alertas:
        print("  Nenhum alerta emitido. Condições estáveis.")
    else:
        for alerta in alertas:
            print(f"  {alerta}")
            
    print("-"*70)
    print(" DECISÕES AUTOMATIZADAS DA IA:")
    if not acoes:
        print(" Nenhuma ação corretiva necessária no momento.")
    else:
        for acao in acoes:
            print(f"  {acao}")
    print("="*70 + "\n")

def main():
    """Loop principal da simulação da missão espacial."""
    print("Iniciando Sistema de Monitoramento de Energia Espacial...")
    time.sleep(1)
    
    ciclos = 5
    for i in range(ciclos):
        dados_atuais = gerar_dados_simulados()
        alertas, acoes, status_modulos = processar_ia_tomada_decisao(dados_atuais)
        exibir_dashboard(dados_atuais, alertas, acoes, status_modulos)
        
        if i < ciclos - 1:
            print("Aguardando próximo pacote de telemetria (3 segundos)...")
            time.sleep(3)

if __name__ == "__main__":
    main()
import random
import time
from datetime import datetime
import abc

# Configuração segura para salvar gráficos sem precisar de interface visual ativa
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


## ESTRUTURA ORIENTADA A OBJETOS


class Sensor(abc.ABC):
    """Classe Abstrata que define a estrutura base de um Sensor IoT."""
    def __init__(self, nome: str, limite_min: float, limite_max: float, unidade: str):
        self._nome = nome
        self._limite_min = limite_min
        self._limite_max = limite_max
        self._unidade = unit_str = unidade
        self._valor_atual = 0.0

    @property
    def nome(self) -> str:
        return self._nome

    @property
    def valor_atual(self) -> float:
        return self._valor_atual

    @property
    def limite_min(self) -> float:
        return self._limite_min

    @property
    def limite_max(self) -> float:
        return self._limite_max

    @property
    def unidade(self) -> str:
        return self._unidade

    @abc.abstractmethod
    def atualizar_leitura(self):
        """Método abstrato para encapsular a lógica de simulação de cada sensor."""
        pass

    def verificar_alerta(self) -> tuple[bool, str]:
        """Verifica se o valor atual infringe os limites de segurança."""
        if self._valor_atual > self._limite_max:
            return True, f"ALERTA: {self._nome} acima do permitido! ({self._valor_atual:.1f}{self._unidade})"
        elif self._valor_atual < self._limite_min:
            return True, f"ALERTA: {self._nome} abaixo do permitido! ({self._valor_atual:.1f}{self._unidade})"
        return False, ""


# Especializações dos Sensores (Herança)
class SensorTemperatura(Sensor):
    def __init__(self):
        super().__init__("SensorTemperatura", limite_min=15.0, limite_max=35.0, unidade="°C")

    def atualizar_leitura(self):
        # ETAPA 3 — Simulação dos Dados (10°C até 45°C)
        self._valor_atual = round(random.uniform(10.0, 45.0), 1)


class SensorUmidade(Sensor):
    def __init__(self):
        super().__init__("SensorUmidade", limite_min=40.0, limite_max=80.0, unidade="%")

    def atualizar_leitura(self):
        # ETAPA 3 — Simulação dos Dados (20% até 100%)
        self._valor_atual = round(random.uniform(20.0, 100.0), 1)


class SensorLuminosidade(Sensor):
    def __init__(self):
        super().__init__("SensorLuminosidade", limite_min=200.0, limite_max=900.0, unidade=" lux")

    def atualizar_leitura(self):
        # ETAPA 3 — Simulação dos Dados (0 até 1000 lux)
        self._valor_atual = round(random.uniform(0.0, 1000.0), 1)


class Ambiente:
    """Agrega os sensores e gerencia o estado geral do ambiente."""
    def __init__(self):
        self.sensores = [SensorTemperatura(), SensorUmidade(), SensorLuminosidade()]
        self._status_critico = False

    def atualizar_ambiente(self) -> list[str]:
        alertas_gerados = []
        self._status_critico = False
        
        for sensor in self.sensores:
            sensor.atualizar_leitura()
            houve_alerta, mensagem = sensor.verificar_alerta()
            if houve_alerta:
                alertas_gerados.append(mensagem)
                self._status_critico = True
                
        return alertas_gerados

    @property
    def situacao(self) -> str:
        return "CRÍTICO" if self._status_critico else "SEGURO"



#  MONITORAMENTO E LOGS


class MonitoramentoIoT:
    """Coordena a simulação, guarda o histórico e renderiza relatórios."""
    def __init__(self):
        self.ambiente = Ambiente()
        self.historico = []  # ETAPA 5 — Histórico das Leituras
        self.total_alertas = 0

    def executar_simulacao(self, total_leituras: int = 50):
        print("Iniciando Sistema Inteligente de Monitoramento de Ambiente...")
        print("-" * 60)
        
        for i in range(1, total_leituras + 1):
            horario_atual = datetime.now().strftime("%H:%M:%S")
            alertas = self.ambiente.atualizar_ambiente()
            
            #  Armazenar no histórico
            for sensor in self.ambiente.sensores:
                self.historico.append({
                    "horario": horario_atual,
                    "sensor": sensor.nome,
                    "valor": sensor.valor_atual
                })
            
            # Contabilizar e disparar alertas textuais imediatos 
            if alertas:
                self.total_alertas += len(alertas)
                for alerta in alertas:
                    print(f"[{horario_atual}] {alerta}")

            # — Dashboard no Terminal (Exibido a cada 5 iterações para evitar poluição visual)
            if i % 5 == 0 or i == total_leituras:
                self._exibir_dashboard(i, horario_atual)
            
            # Simular tempo real (pausa curta de exemplo)
            time.sleep(0.1) 

        self._exibir_relatorio_final()
        self._gerar_grafico()

    def _exibir_dashboard(self, iteracao_atual: int, horario: str):
        print("\n" + "="*20 + f" DASHBOARD ({iteracao_atual} Leituras) " + "="*20)
        print(f"Hora da verificação: {horario}")
        print(f"Status Geral do Ambiente: **{self.ambiente.situacao}**")
        print(f"Alertas acumulados até agora: {self.total_alertas}")
        print("-" * 52)
        for s in self.ambiente.sensores:
            print(f" -> {s.nome}: {s.valor_atual}{s.unidade}")
        print("="*52 + "\n")

    def _exibir_relatorio_final(self):
        
        print("\n" + "#"*22 + " RELATÓRIO FINAL " + "#"*22)
        print(f"Total de Leituras Realizadas: {len(self.historico) // 3}")
        print(f"Total de Alertas Disparados: {self.total_alertas}\n")
        
        nomes_sensores = ["SensorTemperatura", "SensorUmidade", "SensorLuminosidade"]
        
        for nome in nomes_sensores:
            # Filtra os dados específicos do histórico do sensor em questão
            valores = [item["valor"] for item in self.historico if item["sensor"] == nome]
            unidade = next(s.unidade for s in self.ambiente.sensores if s.nome == nome)
            
            media = sum(valores) / len(valores)
            maior = max(valores)
            menor = min(valores)
            
            print(f"--- {nome} ---")
            print(f"  Média das leituras: {media:.2f}{unidade}")
            print(f"  Maior valor registrado: {maior}{unidade}")
            print(f"  Menor valor registrado: {menor}{unidade}\n")
            
        print("#"*61)
        # Link placeholder para validação exigido 
        print("# Link de validação da simulação: https://wokwi.com/projects/exemplo-simulador-iot")
        print("#"*61 + "\n")

    def _gerar_grafico(self):
        """Usa o Matplotlib para gerar um gráfico de linhas contendo o histórico do monitoramento."""
        dados_temp = [item["valor"] for item in self.historico if item["sensor"] == "SensorTemperatura"]
        dados_umid = [item["valor"] for item in self.historico if item["sensor"] == "SensorUmidade"]
        dados_lum = [item["valor"] for item in self.historico if item["sensor"] == "SensorLuminosidade"]
        
        eixo_x = list(range(1, len(dados_temp) + 1))
        
        fig, ax1 = plt.subplots(figsize=(10, 6))
        
        # Plot de Temperatura e Umidade no primeiro eixo Y
        ax1.plot(eixo_x, dados_temp, color='tab:red', label='Temperatura (°C)', linewidth=2)
        ax1.plot(eixo_x, dados_umid, color='tab:blue', label='Umidade (%)', linewidth=2)
        ax1.set_xlabel('Número da Leitura')
        ax1.set_ylabel('Escala: °C / %')
        ax1.tick_params(axis='y')
        
        # Cria um segundo eixo Y para a Luminosidade (escala muito diferente, até 1000)
        ax2 = ax1.twinx()
        ax2.plot(eixo_x, dados_lum, color='tab:orange', label='Luminosidade (lux)', linestyle='--', linewidth=1.5)
        ax2.set_ylabel('Escala: lux')
        ax2.tick_params(axis='y')
        
        plt.title('Histórico de Monitoramento do Ambiente IoT - 50 Leituras')
        fig.tight_layout()
        
        # Junta as legendas de ambos os eixos
        linhas1, labels1 = ax1.get_legend_handles_labels()
        linhas2, labels2 = ax2.get_legend_handles_labels()
        ax1.legend(linhas1 + linhas2, labels1 + labels2, loc='upper left')
        
        # Salva o arquivo final
        plt.savefig('monitoramento_iot.png')
        print("Gráfico 'monitoramento_iot.png' gerado com sucesso!")



# EXECUÇÃO DO PROGRAMA

if __name__ == "__main__":
    sistema = MonitoramentoIoT()
    # Executa as 50 leituras obrigatórias solicitadas pelo desafio
    sistema.executar_simulacao(total_leituras=50)
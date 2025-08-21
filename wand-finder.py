from enum import Enum

class TipoClasse(Enum):
    CONJURADORA = "Conjuradora"
    NAO_CONJURADORA = "Não-Conjuradora"
    HIBRIDA = "Híbrida"

class ClassePersonagem(Enum):
    MAGO = ("Mago", TipoClasse.CONJURADORA)
    BRUXO = ("Bruxo", TipoClasse.CONJURADORA)
    CLERIGO = ("Clérigo", TipoClasse.CONJURADORA)
    DRUIDA = ("Druida", TipoClasse.CONJURADORA)
    GUERREIRO = ("Guerreiro", TipoClasse.NAO_CONJURADORA)
    BARBARO = ("Bárbaro", TipoClasse.NAO_CONJURADORA)
    LADINO = ("Ladino", TipoClasse.NAO_CONJURADORA)
    MONGE = ("Monge", TipoClasse.NAO_CONJURADORA)
    BARDO = ("Bardo", TipoClasse.HIBRIDA)
    PALADINO = ("Paladino", TipoClasse.HIBRIDA)
    RANGER = ("Ranger", TipoClasse.HIBRIDA)
    
    def __init__(self, nome, tipo):
        self.nome = nome
        self.tipo = tipo

class TipoEquipamento(Enum):
    ARMA = "Arma"
    ARMADURA = "Armadura"
    FOCOS = "Foco"
    ESCUDO = "Escudo"
    INSTRUMENTO = "Instrumento"
    ELMO = "Elmo"
    CALCADOS = "Calçados"
    VESTUARIO = "Vestuário"
    ANEL = "Anel"
    AMULETO = "Amuleto"
    LUVAS = "Luvas"
    BRACADEIRA = "Braçadeira"

class EscolaMagia(Enum):
    EVOCACAO = "Evocação"
    ABJURACAO = "Abjuração"
    CONJURACAO = "Conjuração"
    DIVINACAO = "Divinação"
    ENCANTAMENTO = "Encantamento"
    ILUSAO = "Ilusão"
    NECROMANCIA = "Necromancia"
    TRANSMUTACAO = "Transmutação"

class Raridade(Enum):
    INCOMUM = "Incomum"
    RARO = "Raro"
    MUITO_RARO = "Muito Raro"
    LENDARIO = "Lendário"

def carregar_magias():
    return [
        {"Nome": "Bola de Fogo", "Classe": ClassePersonagem.MAGO, "Nível": 3, "Escola": EscolaMagia.EVOCACAO},
        {"Nome": "Curar Ferimentos", "Classe": ClassePersonagem.CLERIGO, "Nível": 1, "Escola": EscolaMagia.EVOCACAO},
        {"Nome": "Raio de Gelo", "Classe": ClassePersonagem.MAGO, "Nível": 2, "Escola": EscolaMagia.EVOCACAO},
        {"Nome": "Invisibilidade", "Classe": ClassePersonagem.BRUXO, "Nível": 2, "Escola": EscolaMagia.ILUSAO},
        {"Nome": "Palavra Curativa", "Classe": ClassePersonagem.BARDO, "Nível": 1, "Escola": EscolaMagia.EVOCACAO},
        {"Nome": "Proteção contra o Bem e Mal", "Classe": ClassePersonagem.PALADINO, "Nível": 1, "Escola": EscolaMagia.ABJURACAO},
        {"Nome": "Seta Infalível de Mordenkainen", "Classe": ClassePersonagem.MAGO, "Nível": 4, "Escola": EscolaMagia.EVOCACAO},
        {"Nome": "Passos sem Pegadas", "Classe": ClassePersonagem.RANGER, "Nível": 2, "Escola": EscolaMagia.TRANSMUTACAO},
        {"Nome": "Arma Espiritual", "Classe": ClassePersonagem.CLERIGO, "Nível": 2, "Escola": EscolaMagia.EVOCACAO},
        {"Nome": "Metamorfose", "Classe": ClassePersonagem.DRUIDA, "Nível": 4, "Escola": EscolaMagia.TRANSMUTACAO},
        {"Nome": "Mísseis Mágicos", "Classe": ClassePersonagem.MAGO, "Nível": 1, "Escola": EscolaMagia.EVOCACAO},
        {"Nome": "Sono", "Classe": ClassePersonagem.BARDO, "Nível": 1, "Escola": EscolaMagia.ENCANTAMENTO},
        {"Nome": "Nuvem de Adagas", "Classe": ClassePersonagem.MAGO, "Nível": 2, "Escola": EscolaMagia.CONJURACAO},
        {"Nome": "Orientação", "Classe": ClassePersonagem.CLERIGO, "Nível": 0, "Escola": EscolaMagia.DIVINACAO},
        {"Nome": "Rajada de Veneno", "Classe": ClassePersonagem.BRUXO, "Nível": 1, "Escola": EscolaMagia.CONJURACAO},
        {"Nome": "Compreender Idiomas", "Classe": ClassePersonagem.BARDO, "Nível": 1, "Escola": EscolaMagia.DIVINACAO},
        {"Nome": "Detectar Magia", "Classe": ClassePersonagem.MAGO, "Nível": 1, "Escola": EscolaMagia.DIVINACAO},
        {"Nome": "Área Escorregadia", "Classe": ClassePersonagem.MAGO, "Nível": 1, "Escola": EscolaMagia.CONJURACAO},
        {"Nome": "Raio de Bruxa", "Classe": ClassePersonagem.BRUXO, "Nível": 1, "Escola": EscolaMagia.EVOCACAO},
        {"Nome": "Toque Chocante", "Classe": ClassePersonagem.MAGO, "Nível": 0, "Escola": EscolaMagia.EVOCACAO},
        {"Nome": "Amizade", "Classe": ClassePersonagem.BARDO, "Nível": 0, "Escola": EscolaMagia.ENCANTAMENTO},
        {"Nome": "Consertar", "Classe": ClassePersonagem.CLERIGO, "Nível": 0, "Escola": EscolaMagia.TRANSMUTACAO},
        {"Nome": "Bênção", "Classe": ClassePersonagem.CLERIGO, "Nível": 1, "Escola": EscolaMagia.ENCANTAMENTO},
        {"Nome": "Escudo da Fé", "Classe": ClassePersonagem.CLERIGO, "Nível": 1, "Escola": EscolaMagia.ABJURACAO},
        {"Nome": "Chama Eterna", "Classe": ClassePersonagem.CLERIGO, "Nível": 2, "Escola": EscolaMagia.EVOCACAO},
        {"Nome": "Silêncio", "Classe": ClassePersonagem.BARDO, "Nível": 2, "Escola": EscolaMagia.ILUSAO},
        {"Nome": "Sugestão", "Classe": ClassePersonagem.BARDO, "Nível": 2, "Escola": EscolaMagia.ENCANTAMENTO},
        {"Nome": "Medo", "Classe": ClassePersonagem.BRUXO, "Nível": 3, "Escola": EscolaMagia.ILUSAO},
        {"Nome": "Raio de Lentidão", "Classe": ClassePersonagem.MAGO, "Nível": 3, "Escola": EscolaMagia.TRANSMUTACAO},
        {"Nome": "Relâmpago", "Classe": ClassePersonagem.MAGO, "Nível": 3, "Escola": EscolaMagia.EVOCACAO},
        {"Nome": "Muralha de Fogo", "Classe": ClassePersonagem.MAGO, "Nível": 4, "Escola": EscolaMagia.EVOCACAO},
        {"Nome": "Porta Dimensional", "Classe": ClassePersonagem.MAGO, "Nível": 4, "Escola": EscolaMagia.CONJURACAO},
        {"Nome": "Raio Solar", "Classe": ClassePersonagem.DRUIDA, "Nível": 5, "Escola": EscolaMagia.EVOCACAO},
        {"Nome": "Teletransporte", "Classe": ClassePersonagem.MAGO, "Nível": 5, "Escola": EscolaMagia.CONJURACAO},
        {"Nome": "Mísseis Mágicos Potenciados", "Classe": ClassePersonagem.MAGO, "Nível": 1, "Escola": EscolaMagia.EVOCACAO},
        {"Nome": "Nevasca", "Classe": ClassePersonagem.DRUIDA, "Nível": 4, "Escola": EscolaMagia.EVOCACAO},
        {"Nome": "Chicote de Espinhos", "Classe": ClassePersonagem.DRUIDA, "Nível": 1, "Escola": EscolaMagia.CONJURACAO},
        {"Nome": "Chamado Animal", "Classe": ClassePersonagem.DRUIDA, "Nível": 2, "Escola": EscolaMagia.ENCANTAMENTO},
        {"Nome": "Controlar Plantas", "Classe": ClassePersonagem.DRUIDA, "Nível": 4, "Escola": EscolaMagia.TRANSMUTACAO},
        {"Nome": "Cura em Massa", "Classe": ClassePersonagem.CLERIGO, "Nível": 5, "Escola": EscolaMagia.EVOCACAO},
        {"Nome": "Ressurreição", "Classe": ClassePersonagem.CLERIGO, "Nível": 7, "Escola": EscolaMagia.NECROMANCIA},
        {"Nome": "Palavra Divina", "Classe": ClassePersonagem.CLERIGO, "Nível": 7, "Escola": EscolaMagia.EVOCACAO},
        {"Nome": "Terremoto", "Classe": ClassePersonagem.CLERIGO, "Nível": 8, "Escola": EscolaMagia.EVOCACAO},
        {"Nome": "Manto do Cruzado", "Classe": ClassePersonagem.PALADINO, "Nível": 3, "Escola": EscolaMagia.EVOCACAO},
        {"Nome": "Ataque Extra", "Classe": ClassePersonagem.PALADINO, "Nível": 5, "Escola": EscolaMagia.ENCANTAMENTO},
        {"Nome": "Aura de Proteção", "Classe": ClassePersonagem.PALADINO, "Nível": 6, "Escola": EscolaMagia.ABJURACAO},
        {"Nome": "Chamado Relâmpago", "Classe": ClassePersonagem.DRUIDA, "Nível": 3, "Escola": EscolaMagia.EVOCACAO},
        {"Nome": "Forma Gasosa", "Classe": ClassePersonagem.BRUXO, "Nível": 3, "Escola": EscolaMagia.TRANSMUTACAO},
        {"Nome": "Visão da Verdade", "Classe": ClassePersonagem.BARDO, "Nível": 3, "Escola": EscolaMagia.DIVINACAO},
        {"Nome": "Manto da Noite", "Classe": ClassePersonagem.BRUXO, "Nível": 4, "Escola": EscolaMagia.ILUSAO}
    ]

def carregar_equipamentos():
    return [
        {"Nome": "Espada Longa +1", "Classe": ClassePersonagem.GUERREIRO, "Raridade": Raridade.INCOMUM, "Tipo": TipoEquipamento.ARMA},
        {"Nome": "Armadura de Couro de Dragão", "Classe": ClassePersonagem.LADINO, "Raridade": Raridade.RARO, "Tipo": TipoEquipamento.ARMADURA},
        {"Nome": "Cajado do Arquimago", "Classe": ClassePersonagem.MAGO, "Raridade": Raridade.LENDARIO, "Tipo": TipoEquipamento.FOCOS},
        {"Nome": "Martelo de Guerra +2", "Classe": ClassePersonagem.PALADINO, "Raridade": Raridade.RARO, "Tipo": TipoEquipamento.ARMA},
        {"Nome": "Escudo de Fé", "Classe": ClassePersonagem.CLERIGO, "Raridade": Raridade.INCOMUM, "Tipo": TipoEquipamento.ESCUDO},
        {"Nome": "Arco Curto de Caçador", "Classe": ClassePersonagem.RANGER, "Raridade": Raridade.INCOMUM, "Tipo": TipoEquipamento.ARMA},
        {"Nome": "Lira Encantada", "Classe": ClassePersonagem.BARDO, "Raridade": Raridade.RARO, "Tipo": TipoEquipamento.INSTRUMENTO},
        {"Nome": "Pact Blade", "Classe": ClassePersonagem.BRUXO, "Raridade": Raridade.INCOMUM, "Tipo": TipoEquipamento.ARMA},
        {"Nome": "Totem do Urso", "Classe": ClassePersonagem.BARBARO, "Raridade": Raridade.RARO, "Tipo": TipoEquipamento.FOCOS},
        {"Nome": "Armadura de Placa +1", "Classe": ClassePersonagem.GUERREIRO, "Raridade": Raridade.RARO, "Tipo": TipoEquipamento.ARMADURA},
        {"Nome": "Machado de Batalha Anão", "Classe": ClassePersonagem.BARBARO, "Raridade": Raridade.INCOMUM, "Tipo": TipoEquipamento.ARMA},
        {"Nome": "Adaga Venenosa", "Classe": ClassePersonagem.LADINO, "Raridade": Raridade.INCOMUM, "Tipo": TipoEquipamento.ARMA},
        {"Nome": "Elmo de Compreensão", "Classe": ClassePersonagem.GUERREIRO, "Raridade": Raridade.RARO, "Tipo": TipoEquipamento.ELMO},
        {"Nome": "Botas de Velocidade", "Classe": ClassePersonagem.MONGE, "Raridade": Raridade.RARO, "Tipo": TipoEquipamento.CALCADOS},
        {"Nome": "Capa de Elfo", "Classe": ClassePersonagem.RANGER, "Raridade": Raridade.INCOMUM, "Tipo": TipoEquipamento.VESTUARIO},
        {"Nome": "Anel de Proteção", "Classe": ClassePersonagem.PALADINO, "Raridade": Raridade.RARO, "Tipo": TipoEquipamento.ANEL},
        {"Nome": "Amuleto de Saúde", "Classe": ClassePersonagem.CLERIGO, "Raridade": Raridade.INCOMUM, "Tipo": TipoEquipamento.AMULETO},
        {"Nome": "Luva de Ferro", "Classe": ClassePersonagem.MONGE, "Raridade": Raridade.INCOMUM, "Tipo": TipoEquipamento.LUVAS},
        {"Nome": "Arco Longo Élfico", "Classe": ClassePersonagem.RANGER, "Raridade": Raridade.RARO, "Tipo": TipoEquipamento.ARMA},
        {"Nome": "Escudo do Leal", "Classe": ClassePersonagem.PALADINO, "Raridade": Raridade.INCOMUM, "Tipo": TipoEquipamento.ESCUDO},
        {"Nome": "Martelo de Trovão", "Classe": ClassePersonagem.CLERIGO, "Raridade": Raridade.RARO, "Tipo": TipoEquipamento.ARMA},
        {"Nome": "Cajado da Serpente", "Classe": ClassePersonagem.DRUIDA, "Raridade": Raridade.INCOMUM, "Tipo": TipoEquipamento.FOCOS},
        {"Nome": "Harpa Encantada", "Classe": ClassePersonagem.BARDO, "Raridade": Raridade.RARO, "Tipo": TipoEquipamento.INSTRUMENTO},
        {"Nome": "Espada Vorpal", "Classe": ClassePersonagem.GUERREIRO, "Raridade": Raridade.LENDARIO, "Tipo": TipoEquipamento.ARMA},
        {"Nome": "Armadura de Mithril", "Classe": ClassePersonagem.LADINO, "Raridade": Raridade.RARO, "Tipo": TipoEquipamento.ARMADURA},
        {"Nome": "Cinto de Força de Gigante", "Classe": ClassePersonagem.BARBARO, "Raridade": Raridade.RARO, "Tipo": TipoEquipamento.BRACADEIRA},
        {"Nome": "Manto de Invisibilidade", "Classe": ClassePersonagem.LADINO, "Raridade": Raridade.LENDARIO, "Tipo": TipoEquipamento.VESTUARIO},
        {"Nome": "Olho de Águia", "Classe": ClassePersonagem.RANGER, "Raridade": Raridade.INCOMUM, "Tipo": TipoEquipamento.ELMO},
        {"Nome": "Pé de Vento", "Classe": ClassePersonagem.MONGE, "Raridade": Raridade.INCOMUM, "Tipo": TipoEquipamento.CALCADOS},
        {"Nome": "Braçadeira de Defesa", "Classe": ClassePersonagem.GUERREIRO, "Raridade": Raridade.RARO, "Tipo": TipoEquipamento.BRACADEIRA},
        {"Nome": "Lâmina Assassina", "Classe": ClassePersonagem.LADINO, "Raridade": Raridade.RARO, "Tipo": TipoEquipamento.ARMA},
        {"Nome": "Escudo Refletor", "Classe": ClassePersonagem.PALADINO, "Raridade": Raridade.RARO, "Tipo": TipoEquipamento.ESCUDO},
        {"Nome": "Cajado do Poder", "Classe": ClassePersonagem.MAGO, "Raridade": Raridade.LENDARIO, "Tipo": TipoEquipamento.FOCOS},
        {"Nome": "Armadura de Escamas de Dragão", "Classe": ClassePersonagem.GUERREIRO, "Raridade": Raridade.LENDARIO, "Tipo": TipoEquipamento.ARMADURA},
        {"Nome": "Arco do Caçador Superior", "Classe": ClassePersonagem.RANGER, "Raridade": Raridade.RARO, "Tipo": TipoEquipamento.ARMA},
        {"Nome": "Adaga da Velocidade", "Classe": ClassePersonagem.LADINO, "Raridade": Raridade.RARO, "Tipo": TipoEquipamento.ARMA},
        {"Nome": "Martelo do Julgamento", "Classe": ClassePersonagem.PALADINO, "Raridade": Raridade.LENDARIO, "Tipo": TipoEquipamento.ARMA},
        {"Nome": "Cajado da Floresta", "Classe": ClassePersonagem.DRUIDA, "Raridade": Raridade.RARO, "Tipo": TipoEquipamento.FOCOS},
        {"Nome": "Lira do Bardo Mestre", "Classe": ClassePersonagem.BARDO, "Raridade": Raridade.LENDARIO, "Tipo": TipoEquipamento.INSTRUMENTO},
        {"Nome": "Machado do Berserker", "Classe": ClassePersonagem.BARBARO, "Raridade": Raridade.RARO, "Tipo": TipoEquipamento.ARMA},
        {"Nome": "Armadura de Couro de Sombras", "Classe": ClassePersonagem.LADINO, "Raridade": Raridade.RARO, "Tipo": TipoEquipamento.ARMADURA},
        {"Nome": "Elmo do Telepata", "Classe": ClassePersonagem.MAGO, "Raridade": Raridade.RARO, "Tipo": TipoEquipamento.ELMO},
        {"Nome": "Botas de Seven-League", "Classe": ClassePersonagem.MONGE, "Raridade": Raridade.LENDARIO, "Tipo": TipoEquipamento.CALCADOS},
        {"Nome": "Capa do Arauto", "Classe": ClassePersonagem.BARDO, "Raridade": Raridade.RARO, "Tipo": TipoEquipamento.VESTUARIO},
        {"Nome": "Anel dos Três Desejos", "Classe": ClassePersonagem.MAGO, "Raridade": Raridade.LENDARIO, "Tipo": TipoEquipamento.ANEL},
        {"Nome": "Amuleto dos Planos", "Classe": ClassePersonagem.CLERIGO, "Raridade": Raridade.LENDARIO, "Tipo": TipoEquipamento.AMULETO},
        {"Nome": "Luvas de Ogre Power", "Classe": ClassePersonagem.BARBARO, "Raridade": Raridade.RARO, "Tipo": TipoEquipamento.LUVAS},
        {"Nome": "Arco do Sol", "Classe": ClassePersonagem.RANGER, "Raridade": Raridade.LENDARIO, "Tipo": TipoEquipamento.ARMA},
        {"Nome": "Escudo do Invulnerável", "Classe": ClassePersonagem.PALADINO, "Raridade": Raridade.LENDARIO, "Tipo": TipoEquipamento.ESCUDO}
    ]

def recomendar_magias(classe, nivel):
    recomendacoes = []
    magias = carregar_magias()
    
    if classe.tipo == TipoClasse.CONJURADORA:
        for magia in magias:
            if magia["Classe"] == classe and magia["Nível"] <= nivel:
                recomendacoes.append(magia["Nome"])
    
    elif classe.tipo == TipoClasse.HIBRIDA:
        for magia in magias:
            if magia["Classe"] == classe and magia["Nível"] <= max(1, nivel // 2):
                recomendacoes.append(magia["Nome"])
    
    return recomendacoes[:5]  

def recomendar_equipamentos(classe, nivel):
    recomendacoes = []
    equipamentos = carregar_equipamentos()
    
    if nivel >= 17:
        raridade = Raridade.LENDARIO
    elif nivel >= 11:
        raridade = Raridade.MUITO_RARO
    elif nivel >= 5:
        raridade = Raridade.RARO
    else:
        raridade = Raridade.INCOMUM
    
    if classe.tipo == TipoClasse.NAO_CONJURADORA:
        for equipamento in equipamentos:
            if equipamento["Classe"] == classe and equipamento["Raridade"] == raridade:
                recomendacoes.append(equipamento["Nome"])
    
    elif classe.tipo == TipoClasse.HIBRIDA:
        for equipamento in equipamentos:
            if equipamento["Classe"] == classe and equipamento["Raridade"] == raridade:
                if equipamento["Tipo"] in [TipoEquipamento.ARMA, TipoEquipamento.ARMADURA, TipoEquipamento.ESCUDO]:
                    recomendacoes.append(equipamento["Nome"])
    
    else:
        for equipamento in equipamentos:
            if equipamento["Classe"] == classe and equipamento["Raridade"] == raridade:
                if equipamento["Tipo"] in [TipoEquipamento.FOCOS, TipoEquipamento.AMULETO, 
                                          TipoEquipamento.ANEL, TipoEquipamento.VESTUARIO]:
                    recomendacoes.append(equipamento["Nome"])
    
    return recomendacoes[:5]

def exibir_classes_disponiveis():
    print("Classes disponíveis:")
    for i, classe in enumerate(ClassePersonagem, 1):
        print(f"{i}. {classe.nome} ({classe.tipo.value})")

def obter_classe_usuario():
    try:
        classe_idx = int(input("\nEscolha o número da classe do seu personagem: ")) - 1
        return list(ClassePersonagem)[classe_idx]
    except (ValueError, IndexError):
        return None

def obter_nivel_usuario():
    try:
        nivel = int(input("Digite o nível do seu personagem (1-20): "))
        if 1 <= nivel <= 20:
            return nivel
        return None
    except ValueError:
        return None

def exibir_recomendacoes(classe, nivel, magias, equipamentos):
    print(f"\nRecomendações para {classe.nome} nível {nivel}:")
    
    if magias:
        print("\nMagias Recomendadas:")
        for magia in magias:
            print(f"- {magia}")
    else:
        print("\nEsta classe não possui magias recomendadas para este nível.")
    
    if equipamentos:
        print("\nEquipamentos Recomendados:")
        for equipamento in equipamentos:
            print(f"- {equipamento}")
    else:
        print("\nNenhum equipamento recomendado para este nível e classe.")
    
    print(f"\nLógica de recomendação:")
    if classe.tipo == TipoClasse.CONJURADORA:
        print("- Classe conjuradora: prioridade em magias de até seu nível")
    elif classe.tipo == TipoClasse.NAO_CONJURADORA:
        print("- Classe não-conjuradora: prioridade em equipamentos de combate")
    else:
        print("- Classe híbrida: magias de nível reduzido e equipamentos versáteis")

def main():
    print("Sistema Especialista de Recomendação para D&D 5ª Edição")
    print("=======================================================")
    
    exibir_classes_disponiveis()
    
    classe = obter_classe_usuario()
    if not classe:
        print("Classe inválida. Por favor, tente novamente.")
        return
    
    nivel = obter_nivel_usuario()
    if not nivel:
        print("Nível inválido. Deve ser um número entre 1 e 20.")
        return
    
    magias_recomendadas = recomendar_magias(classe, nivel)
    equipamentos_recomendados = recomendar_equipamentos(classe, nivel)
    
    exibir_recomendacoes(classe, nivel, magias_recomendadas, equipamentos_recomendados)

if __name__ == "__main__":
    main()
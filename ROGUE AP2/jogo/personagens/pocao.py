import random

class Pocao:
    def __init__(self, tesouro):
        while True:
            x = random.randint(0, 9)
            y = random.randint(0, 9)
            if not (x == y == 0) and not (x == y == 9) and [x, y] != tesouro.posicao:
                break

        self.posicao = [x, y]

        self.efeito = random.choices(
            ["Pocao de vida","Pocao de forca", "Pocao de defesa"],
            [0.3, 0.3, 0.3]
        )[0]

    def aplicar_pocao(self, aventureiro):
        match self.efeito:
            case "Pocao de vida":
                aventureiro.status = f"{aventureiro.nome}Encontrou uma poção de vida"
                aventureiro.vida_max *= 2
                aventureiro.vida = aventureiro.vida_max
            case "Pocao de força":
                aventureiro.status = f"{aventureiro.nome}Encontrou uma poção de força"
                aventureiro.forca += 15
            case "Pocao de defesa":
                aventureiro.status = f"{aventureiro.nome}Encontrou uma poção de defesa"
                aventureiro.defesa += 10

    def exportar(self):
        return {"posicao": self.posicao}

    def importar(self, dados):
        self.posicao = dados["posicao"]


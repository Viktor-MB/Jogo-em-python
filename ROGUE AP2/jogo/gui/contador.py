class Contador:
    
    def definir(self):
        self.rodadas = 0
    
    def contar(self):
        self.rodadas += 1
    
    def mostrar(self):
        return self.rodadas
    
    def exportar(self):
        return {"rodadas": self.rodadas}
    
    def importar(self, dados):
        self.rodadas = dados["rodadas"]

contador = Contador()
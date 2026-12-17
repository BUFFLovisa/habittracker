class Chips:
    def __init__(self, pris, smak, märke):
        self.smak = smak
        self.märke = märke
        self.pris = pris
        self.kopt_idag = False
        self.pengar_sparade = 0
        self.sparat_pengar = True


    def Spara(self):
        if self.kopt_idag:
            self.sparat_pengar = True

    def ny_dag(self):
        if not self.kopt_idag:
            return

        if self.kopt_idag:
            self.pengar_sparade += self.pris
            
class vetej:
    def __init__(self):
        self.dag = 1

        

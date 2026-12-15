"""Smart Hospital Bed Manager Simulator - triage-based allocation."""
from dataclasses import dataclass,field
@dataclass
class Patient:
    name:str; ward:str; severity:int  # 1 low .. 5 critical
@dataclass
class Hospital:
    wards:dict=field(default_factory=lambda:{"ICU":4,"General":10,"Paediatric":6,"Maternity":5})
    occupied:dict=field(default_factory=dict)
    waiting:list=field(default_factory=list)
    def admit(self,p):
        used=self.occupied.get(p.ward,0)
        if used<self.wards[p.ward]:
            self.occupied[p.ward]=used+1
            return f"ADMITTED {p.name} -> {p.ward} (severity {p.severity})"
        self.waiting.append(p); self.waiting.sort(key=lambda x:-x.severity)
        return f"WAITLIST {p.name} -> {p.ward} full (severity {p.severity})"
    def discharge(self,ward):
        if self.occupied.get(ward,0)>0:
            self.occupied[ward]-=1
            nxt=[p for p in self.waiting if p.ward==ward]
            if nxt:
                p=nxt[0]; self.waiting.remove(p); return self.admit(p)
            return f"Discharged one patient from {ward}; bed free"
        return f"{ward} already empty"
    def status(self):
        for w,cap in self.wards.items():
            used=self.occupied.get(w,0)
            print(f"{w:<12} {used}/{cap} occupied ({used/cap*100:.0f}%)")
        print("Waiting:",[(p.name,p.ward,p.severity) for p in self.waiting])

if __name__=="__main__":
    h=Hospital()
    patients=[Patient("Asha","ICU",5),Patient("Rohan","ICU",4),Patient("Meera","ICU",5),
              Patient("Dev","ICU",3),Patient("Ira","ICU",5),Patient("Kabir","General",2),
              Patient("Sana","Paediatric",3)]
    for p in patients: print(h.admit(p))
    print(); h.status()
    print("\n",h.discharge("ICU")); print(); h.status()

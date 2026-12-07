from dataclasses import asdict, dataclass
import json

CAI_SUSPECTE = ("\\Temp\\", "\\Roaming\\")


@dataclass
class Proces:
    pid: int
    nume: str
    user: str
    cale: str

    def e_suspect(self) -> bool:
        return any(parte in self.cale for parte in CAI_SUSPECTE)


p = Proces(3120, "update.exe", "ana", r"C:\Users\ana\AppData\Local\Temp\update.exe")
print(p.pid, p.nume)
print(p)
print(p.e_suspect())

SUSPECTE_ID = {4625, 1102, 7045}


@dataclass
class Eveniment:
    id: int
    nivel: str
    sursa: str
    cont: str
    mesaj: str

    def e_suspect(self) -> bool:
        return self.id in SUSPECTE_ID or self.nivel == "critical"


ev_test = Eveniment(4625, "warning", "Security", "administrator", "An account failed to log on")
print("ev_test suspect:", ev_test.e_suspect())


def procese_din_json(cale):
    with open(cale, encoding="utf-8") as f:
        return [Proces(**d) for d in json.load(f)]


def evenimente_din_json(cale):
    with open(cale, encoding="utf-8") as f:
        return [Eveniment(**d) for d in json.load(f)]


procese = procese_din_json("windows/start/procese.json")
print("procese:", len(procese))
print("suspecte:", sum(1 for p in procese if p.e_suspect()))

@dataclass
class Inventar:
    procese: list

    @classmethod
    def din_json(cls, cale):
        with open(cale, encoding="utf-8") as f:
            return cls([Proces(**d) for d in json.load(f)])

    def __len__(self):
        return len(self.procese)



    def suspecte(self):
        return [p for p in self.procese if p.e_suspect()]

    def pe_user(self):
        grupare = {}
        for p in self.procese:
            grupare.setdefault(p.user, []).append(p.nume)
        return grupare


inv = Inventar.din_json("windows/start/procese.json")
print("procese:", len(inv))



def suspecte(self):
        return [p for p in self.procese if p.e_suspect()]

def pe_user(self):
        grupare = {}
        for p in self.procese:
            grupare.setdefault(p.user, []).append(p.nume)
        return grupare

for p in inv.suspecte():
    print(f"  [{p.pid}] {p.nume}  {p.cale}")
print(inv.pe_user())



def main():
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("capturi")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()

    inv = Inventar.din_json(a.capturi + "/procese.json")
    ev = evenimente_din_json(a.capturi + "/evenimente.json")
    suspecte = inv.suspecte()
    alarma = [e for e in ev if e.e_suspect()]

    if a.json:
        raport = {
            "suspecte": [asdict(proc) for proc in suspecte],
            "alarma": [asdict(item) for item in alarma],
        }
        print(json.dumps(raport, indent=2, ensure_ascii=False))
        return

    print(f"Procese: {len(inv)} | suspecte: {len(suspecte)}")
    for proc in suspecte:
        print(f"  [{proc.pid}] {proc.nume}  ({proc.user})  {proc.cale}")

    print(f"Evenimente: {len(ev)} | alarma: {len(alarma)}")
    for item in alarma:
        print(f"  {item.id} [{item.nivel}] {item.cont}: {item.mesaj}")


if __name__ == "__main__":
    main()
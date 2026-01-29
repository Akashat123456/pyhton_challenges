class Patient:
    def __init__(self, pid, name, disease):
        self.pid = pid
        self.name = name
        self.disease = disease

class Hospital:
    def __init__(self):
        self.patients = {}

    def admit(self, pid, name, disease):
        self.patients[pid] = Patient(pid, name, disease)
        print(f"Patient {name} admitted.")

    def discharge(self, pid):
        if pid in self.patients:
            print(f"Patient {self.patients[pid].name} discharged.")
            del self.patients[pid]
        else:
            print("Patient not found.")

    def show_patients(self):
        if not self.patients:
            print("No patients admitted.")
        for p in self.patients.values():
            print(f"[{p.pid}] {p.name} - {p.disease}")


# Example usage
hospital = Hospital()
hospital.admit(1, "Akash", "Fever")
hospital.admit(2, "Ravi", "Infection")

hospital.show_patients()

hospital.discharge(1)

hospital.show_patients()

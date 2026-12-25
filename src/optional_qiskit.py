from dense import labels, errors, circuit
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

def check(m, gate):
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.cx(0,1)
    for bits in [m, errors[gate]]:
        if bits[1]=="1": qc.x(0)
        if bits[0]=="1": qc.z(0)
        qc.barrier()
    qc.cx(0,1)
    qc.h(0)
    # Qiskit prints q1 first, so reverse each label for Alice-first.
    dist = Statevector.from_instruction(qc).probabilities_dict()
    for label, p in zip(labels,circuit(m,gate)):
        assert abs(p-dist.get(label[::-1],0))<1e-9
    return qc

for m in labels:
    for g in errors:
        check(m,g)
print(check("10","X").draw("text"))
print("All Qiskit comparisons passed")
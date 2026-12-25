from math import sqrt
from random import Random
from collections import Counter

# Basis order is Alice then Bob: 00, 01, 10, 11.
labels = ["00","01","10","11"]
def H(v):
    a,b,c,d = v
    return [x/sqrt(2) for x in (a+c,b+d,a-c,b-d)]

def CX(v):
    a,b,c,d = v
    return [a,b,d,c]

def encode(v, bits):
    a,b,c,d = v
    if bits[1]=="1": a,b,c,d = c,d,a,b  # X exchanges Alice's halves
    if bits[0]=="1": c,d = -c,-d        # Z changes their relative sign
    return [a,b,c,d]

errors = {"I":"00","X":"01","Z":"10","XZ":"11"}
def circuit(message, error="I"):
    shared = CX(H([1,0,0,0]))
    sent = encode(shared,message)
    received = encode(sent,errors[error])
    decoded = H(CX(received))
    probs = [abs(x)**2 for x in decoded]
    assert abs(sum(probs)-1)<1e-10
    return probs

def run(message, error="X", rate=0.1, shots=1024, seed=42):
    assert message in labels and 0 <= rate <= 1 and shots>0
    rng = Random(seed)
    counts = Counter()
    for _ in range(shots):
        gate = error if rng.random()<rate else "I"
        outcome = rng.choices(labels, weights=circuit(message,gate))[0]
        counts[outcome]+=1
    return [counts[m] for m in labels]

def validate():
    for m in labels:
        for gate,bits in errors.items():
            expected = int(m,2)^int(bits,2)
            assert circuit(m,gate)[expected]>0.999999
    print("16 gate and message checks passed")
    print("X rate   sent    00    01    10    11    correct")
    for p in [0,0.1,0.25,0.5,1]:
        for m in labels:
            row = run(m,rate=p)
            print(f"{p:6.0%}     {m}",*(f"{x:5}" for x in row),
                  f"   {row[int(m,2)]/1024:6.2%}")

if __name__ == "__main__":
    validate()

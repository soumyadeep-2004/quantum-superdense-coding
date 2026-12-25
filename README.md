# Superdense coding over a noisy quantum channel

How does an error on one transmitted qubit affect a two-bit message? This project simulates the superdense coding protocol, checks all four messages against four channel operations, and measures how often the receiver recovers both bits.

**Main result** — With a 10% probability of an X error, the simulator recovered the complete message in **90.13%** of trials across 20 runs. Theory predicts 90%.

[Experiment notebook](Soumyadeep_Paul_Superdense.ipynb) · [Presentation](Soumyadeep_Paul_Superdense_Coding.pdf) · [PowerPoint](Soumyadeep_Paul_Superdense_Coding.pptx) · [Raw counts](results.txt)

## Quick start

Use Python 3.11 from the project root. The core simulator and demo use only the standard library.

~~~bash
python dense.py
python demo.py
~~~

- [dense.py](dense.py) checks 16 message and error combinations, then prints measurement counts at five noise levels.
- [demo.py](demo.py) displays a histogram for one message and repeats a fixed 10% noise experiment across 20 seeds.

For an interactive walkthrough, open the notebook in Jupyter or upload it to [Google Colab](https://colab.research.google.com/). Run the cells in order. The notebook includes the simulator and saved outputs.

## Try the experiment

Edit the first three settings in the demo and rerun it.

~~~python
message = "10"  # 00, 01, 10 or 11
error = "X"     # I, X, Z or XZ
rate = 0.10     # Probability of applying the selected operation
~~~

Set the rate to 1.0 and switch from X to Z. The output changes from **11** to **00**. The two errors affect different decoded bits. The final 20-seed benchmark stays fixed so you can compare your changes against the original experiment.

## How the protocol works

Alice and Bob first share a Bell pair. Alice can then communicate two classical bits by sending her half of the pair to Bob. Each trial consumes a fresh pair, so the one-qubit transmission count excludes the cost of distributing entanglement.

![quantum circuit](results/graphs/quantum_circuit.png)

1. **Prepare.** Apply a Hadamard gate to Alice’s qubit and a controlled X gate from Alice to Bob.
2. **Encode.** For message ab, Alice applies X when b is 1, followed by Z when a is 1.
3. **Transmit.** The channel applies the selected error with probability p. Otherwise it leaves Alice’s qubit unchanged.
4. **Decode.** Bob applies controlled X followed by Hadamard on Alice’s former qubit. He measures both qubits in Alice-first order.

| Message | Alice’s gates | State before transmission |
|:---:|:---|:---|
| 00 | Identity | (∣00⟩ + ∣11⟩) / √2 |
| 01 | X | (∣01⟩ + ∣10⟩) / √2 |
| 10 | Z | (∣00⟩ − ∣11⟩) / √2 |
| 11 | X then Z | (∣01⟩ − ∣10⟩) / √2 |

![bell state encoding](results/graphs/bell_state_encoding.png)

The simulator stores amplitudes in the order 00, 01, 10, 11. These gates preserve real amplitudes for the chosen initial state. Squaring the magnitude of each amplitude gives its measurement probability.

## Validation

The expected decoded message is the original message XOR the error mask. The simulator checks this prediction against the state-vector probabilities for all 16 combinations.

| Channel operation | Mask | Input 10 becomes | Effect |
|---|:---:|:---:|---|
| Identity | 00 | 10 | Both bits survive |
| X | 01 | 11 | Right bit flips |
| Z | 10 | 00 | Left bit flips |
| X then Z | 11 | 01 | Both bits flip |

All 16 checks passed. With a clean channel, Bob recovered all four messages correctly across 4,096 trials.

![confusion matrix](results/graphs/confusion_matrix.png)

## Results

The table shows input 10 with 1,024 trials per noise level and random seed 42. The same seed gives each input the same sequence of channel errors. The [full results](results.txt) include every input.

| X error probability | Correct messages | Observed accuracy | Expected accuracy |
|---:|---:|---:|---:|
| 0% | 1,024 | 100.00% | 100% |
| 10% | 927 | 90.53% | 90% |
| 25% | 782 | 76.37% | 75% |
| 50% | 521 | 50.88% | 50% |
| 100% | 0 | 0.00% | 0% |

![accuracy vs noise](results/graphs/accuracy_vs_noise.png)

At 10% noise, Bob received 10 in 927 trials and 11 in 97 trials. Repeating the experiment with seeds 0 through 19 gave a mean accuracy of **90.13%** across 20,480 trials. Individual runs ranged from 88.38% to 92.19%.

![theoretical vs experimental](results/graphs/theoretical_vs_experimental.png)

### Why message and bit accuracy differ

An X error changes exactly one of the two decoded bits. At error probability p, the expected whole-message accuracy is **1 − p**, while the expected fraction of correct individual bits is **1 − p/2**. ![accuracy vs noise](results/graphs/accuracy_vs_noise.png)

At 10% noise, these are 90% and 95% respectively.

The reported values measure raw decoding accuracy. If the receiver knows that X occurs on every transmission, applying X again can undo it.

![statistical analysis](results/graphs/statistical_analysis.png)

## Regenerate the figures

Run these commands from the repository root. The plotting dependencies are optional for the simulator.

~~~bash
python -m pip install -r requirements.txt
python generate_graphs.py
~~~

The script writes six PNG files to results/graphs/. The assertions check the original seed and sample counts. Update the expected counts if you change the benchmark.

## Optional Qiskit verification

[optional_qiskit.py](optional_qiskit.py) reconstructs the circuit in Qiskit and compares its exact probabilities with the Python model. It reverses Qiskit’s displayed bit strings to match the Alice-first convention.

~~~bash
python -m pip install qiskit
python optional_qiskit.py
~~~

This optional check has not been executed. All reported results come from the standalone Python simulator.

## Limitations and future work

The model assumes ideal Bell-pair preparation, decoding and readout. The probability sweep covers X errors only. A useful extension would compare the same circuit under combined X and Z noise, then measure how hardware readout errors change the observed distribution.

## Author and acknowledgements

**Soumyadeep Paul**  
B.Tech. Third Year, Department of Computer Science and Technology  
Indian Institute of Engineering Science and Technology, Shibpur

Developed for the **1M1B Quantum Computing Internship in collaboration with IBM**. The project extends the *Quantum Computing Internship Handbook*, Beginner Project 7, “Superdense Coding Protocol”, with a channel noise experiment and repeatability analysis.

**AI assistance disclosure** — OpenAI ChatGPT assisted with experimental design, implementation, code execution, analysis, documentation and presentation preparation.

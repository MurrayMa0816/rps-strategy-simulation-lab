# Strategy Simulation Lab: Repeated Rock–Paper–Scissors

[中文说明](README.md)

This lab teaches students to isolate a change in a simulation, explain the limits of the resulting evidence, and decide what a further run could resolve. The example crosses two player policies with two opponent schedules. Both schedules contain 20 instances of each move. The counter anticipates the original fixed cycle from the round number. The simulation never passes the opponent's current move to either policy.

## Reproduce the numerical results

Use Python 3.11 from the project root. The simulation and tests use the standard library.

```sh
python -m unittest -v
python lab.py simulate --output results/main
python lab.py transfer --output results/transfer
```

The four comparisons use 30 game seeds each and 60 rounds per game. The fixed-rock policy averages 0 in either schedule. The counter averages 1.0000 against the original periodic opponent and 0.0283 over the 30 shuffled schedules. The shuffled value describes this set of simulations. Under uniform shuffling the expected value is zero. See the archived [main simulation](reproduction/simulation) and [phase-shift exercise](reproduction/transfer). Each includes a round-level CSV and machine-readable summaries.

## Conduct the lab

1. **Before running.** Save a prediction and a proposed comparison. The AI tutor receives the task rules and that first answer. It checks whether the plan changes both policy and schedule and asks a question without choosing a corrected pair. Revise the plan and write down why.
2. **During analysis.** Save a provisional claim. The AI tutor receives the claim, the summary and a short preview of the round records. It points to a condition and fields to verify. Filter the complete CSV, check a hand-scored example, recalculate the relevant mean and note which rows support the decision.
3. **After analysis.** Submit a draft conclusion. The AI tutor flags one claim that goes beyond the available evidence and suggests a question to test its scope. Record whether the suggestion was supported and save a revised conclusion.
4. **Individual assessment.** Change the periodic opponent's starting move. Ask each student to predict the result, select comparison runs, cite the evidence and explain whether another run is needed. Allow the simulator and records but pause AI. Score comparison, evidence and justification for a further run separately. The instructor can give an equivalent written or oral task.

Use the [student worksheet](docs/worksheet.md) with the first three steps. The examples in `examples/` are authored practice answers. Feedback in the reproduction directory was generated from those examples, with no student data.

## Generate and record model feedback

```sh
python lab.py feedback before --answer examples/before.txt --output session/before
```

This saves the complete prompt in `messages.json`. Replace `before` with `during` or `after` for the other stages. The numerical results associated with each stage are added by the program. Instructors should collect the initial response before supplying prompts or revealing the next set of results.

To send the same message to a local model, download the [pinned Qwen GGUF weights](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/tree/91cad51170dc346986eccefdc2dd33a9da36ead9) and use the [llama.cpp b13718 release](https://github.com/ggml-org/llama.cpp/releases/tag/b13718). Start the local server and run:

```sh
llama-server -m qwen2.5-1.5b-instruct-q4_k_m.gguf --alias qwen2.5-1.5b-instruct-q4_k_m --host 127.0.0.1 --port 8085 -c 4096 -ngl 0 -t 4 -np 1
python lab.py feedback before --answer examples/before.txt --output local_trial/before --model qwen2.5-1.5b-instruct-q4_k_m
```

Use `--protocol initial` to replay the initial, less structured prompts. The default is `guided`. Each run saves the exact request and raw response, along with the model alias and settings. See the [technical trial and its review](reproduction/model_review.md) for checkpoints and limitations.

The project code and original documentation are distributed under the [MIT License](LICENSE). Follow the upstream licenses for the model and runtime.

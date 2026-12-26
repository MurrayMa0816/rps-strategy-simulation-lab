# Local model trial and review

**One model, six calls.** The three stages were each run once with the initial prompt and once with a more structured prompt. The same authored example answers were used. Each request started from its own messages. The test shows what the tutor returned on these particular inputs. The simulation numerical outputs and responses are separate.

- Model: Qwen2.5-1.5B-Instruct-GGUF, Q4_K_M, weight revision `91cad51170dc346986eccefdc2dd33a9da36ead9`.
- Weight file: `qwen2.5-1.5b-instruct-q4_k_m.gguf`, SHA-256 `6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e`.
- Runtime: llama.cpp b13718, commit `5595b906d`, Windows x86-64, CPU, 4 threads, context 4,096 and one concurrent slot. Request temperature 0, top-p 1, seed 20261226, token limit 160, no tools. Date: 26 December 2026.
- Input samples are in `examples/`. Each output folder contains the system and user messages, full request and response JSON, plain text feedback and session metadata. Code option `--protocol initial` re-creates the prompts in `ai_trial`. The default `guided` option re-creates those in `ai_guided`.

## Review of the recorded responses

| Stage | Initial response | Guided response | Instructor or learner check |
| --- | --- | --- | --- |
| Before | [Raw text](ai_trial/before/feedback.txt). Quotes the shuffle rule, but confuses policy and schedule and leaves the proposed comparison unchecked. | [Raw text](ai_guided/before/feedback.txt). Identifies that both factors change and says to hold schedule fixed. It omits the requested question. | Ask which condition stays the same when comparing two policies. Student chooses a pair and explains the choice before seeing the output. |
| During | [Raw text](ai_trial/during/feedback.txt). Points to rounds from one configuration. Checking a single configuration leaves the mixed comparison unresolved. | [Raw text](ai_guided/during/feedback.txt). Names both factors and the right fields. It reverses the order of the named policies and leaves the fixed-rock opponent implicit. | Filter both policies under the same schedule and check corresponding records. Use the first three rounds to check scoring and the complete game to compute a mean. |
| After | [Raw text](ai_trial/after/feedback.txt). Treats equal move counts as uncertain even though the simulator fixes them. The suggestion to look for a pattern is too broad. | [Raw text](ai_guided/after/feedback.txt). Asks a useful question about whether the advantage depends on schedule. Its paraphrase merges the learner's separate claims about periodic and shuffled opponents. | Split the two claims. For periodic opponents, change the starting position while preserving counts and policy. For shuffling, distinguish a 30-schedule sample mean from the expected payoff. |

## Example decisions after reading the feedback

These example decisions are provided for instruction. Before running, hold the schedule fixed when comparing policies. During analysis, compare the two policy means against the periodic opponent, then repeat the same comparison against the shuffled opponent. Check the first three periodic counter rows against the winning-move rule before moving to the whole CSV. After analysis, conclude that the tested counter wins against the original matched sequence and report 0.0283 as the observed shuffled mean. For the open question about repeating opponents, specify a new starting position without changing either the move frequencies or the counter.

The guided outputs gave specific points to check but still needed corrections. The instructor can replace an inaccurate prompt with the check shown in the last column. The individual task assesses whether the learner can make the corresponding decisions and justify them with evidence after the practice.

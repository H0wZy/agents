---
name: concilium
description: >
  Council of five agents (numa, cato, agrippa, janus and the outsider
  peregrinus) that judges one real decision: independent votes, anonymous
  cross-review, one verdict. Use when
  the user types /concilium or asks for "o conselho", "leva pro conselho",
  "council this". Not for facts, simple tasks or choices with an obvious
  default; for a costly decision, offer it instead of starting it.
---

# Concilium

Method from Andrej Karpathy's llm-council (opinions, anonymous review, chairman), run on Claude subagents. The orchestrator is the chairman and does not vote.

| Seat | Angle |
|---|---|
| `numa` | The rules: settled decisions, audience, money |
| `cato` | The opposition: does everything to reject |
| `agrippa` | Execution: real work, what breaks, first step |
| `janus` | Alternatives, upside, reversibility |
| `peregrinus` | The outsider: no project context, first reaction |

## 1. Brief

Write one neutral brief for the four seats that know the project: the decision as a question, the options on the table, what is at stake, the constraints, and the paths worth reading (3 to 6, with lines when known). Leave your own opinion out. If the question is too vague to vote on, ask the user one question first.

Write a second, short brief for `peregrinus`: the same question and options in everyday words, as someone from outside would hear it. No project name, paths, jargon, history, earlier decisions or hint of what the others think. Explain only what the person who meets the result would see.

## 2. Independent votes

Start the five seats in one message: the first four as agents, each with the brief and no `name`, `model` or `effort`: those come from the definitions. No seat sees another's answer.

`peregrinus` is not spawned with the Agent tool, which would show him the folder name and the last commits. Save his brief to a file in the scratchpad and run `python <this skill's folder>/peregrinus.py BRIEF.txt`. It prints his opinion and a `SESSION` id.

If a seat fails, go on with the rest and say so in the verdict.

**Other models (only when the user asks, e.g. "conselho completo"):** send the same brief to `mcp__codex__ask_codex` and `mcp__antigravity__ask_antigravity`. It is the only real diversity of models, since the five seats share one. The text goes to OpenAI and Google: no secrets or personal data, and paths only with the user's ok.

## 3. The council sits together: anonymous cross-review

Label the opinions A, B, C... in random order, remove seat names, and send the whole set to all five seats, `peregrinus` included. The four agents get it by `SendMessage` (agent id, so they keep their context); he gets a copy in plain Portuguese, without paths, by running the script again with the new file and his `SESSION` id. Each one answers with the strongest, the biggest blind spot, what everyone missed, and its final vote. The outsider's opinion is marked as the outsider's: the others must answer what he did not understand.

Skip this round only when all five agree and the decision is easy to undo; say that it was skipped.

## 4. Verdict

Check the facts that decide the outcome yourself before repeating them. Weigh arguments, not only votes. Do not force agreement: a real split goes to the user as a split. Agreement between seats is not proof, because they share a model and a brief.

Answer the user in their language, short:

1. **Verdict:** approve, approve with adjustment, reject, or split; one sentence why.
2. **Votes:** table with seat, first vote, final vote, main reason.
3. **Strongest objection still standing**, even when approved, and what the outsider did not understand.
4. **First step**, and what would make us go back.
5. The decision the user has to make, when it is theirs. The council advises; the user decides.

Write nothing to project docs until the user accepts the verdict.

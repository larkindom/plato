---
name: synthesize
description: Turn user research - interview notes, meeting transcripts, support tickets, survey answers, Slack threads - into ranked findings and recommendations. Use when asked to synthesize research, find themes, summarize what users are saying, or decide what to build from feedback.
---

# Synthesize

Load the `plato` skill first if this session has not.

## Steps

1. **Gather** every source the person named, and say which you could not read. Note who each
   source is (role, segment) and how many people it covers.
2. **Pull observations, not opinions.** One line per thing a user did, said or struggled with,
   with its source. Keep the user's own words where they carry the point, without names.
3. **Cluster** observations into findings. Name each finding as a problem in the user's terms.
4. **Rank** findings by how many people hit it × how much it costs them each time. Show the counts.
5. **Look for the conflicts.** Where an anecdote contradicts the data, keep both and say what the
   data might be missing; the anecdote is usually right.
6. **Recommend.** For the top findings, one recommendation each, and the cheapest next step to act
   on it. Say what the research cannot tell you.
7. **Remember** each top finding with kind `finding` and its sources.

## Output

A short ranked table (finding, people, severity, evidence), then recommendations, then the gaps.
Keep client names and personal data out of anything stored or shared.

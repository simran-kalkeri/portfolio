import test from "node:test";
import assert from "node:assert/strict";
import { notesAnswer, preflight } from "../lib/guide.ts";

const firstChunk = (question) => {
  const result = preflight(question, []);
  return "reply" in result ? result.reply.reason : result.chunks[0].id;
};

test("interview-style questions about Simran go to the matching About section", () => {
  assert.equal(firstChunk("what does she do when she is stuck at something?"), "about-me:how-simran-handles-problems-and-getting-stuck");
  assert.equal(firstChunk("What are her strengths?"), "about-me:simran-s-strengths");
  assert.equal(firstChunk("Why should we hire her?"), "about-me:simran-s-strengths");
  assert.equal(firstChunk("How does she learn new things?"), "about-me:how-simran-learns-new-things");
  assert.equal(firstChunk("Is she a fast learner?"), "about-me:how-simran-learns-new-things");
  assert.equal(firstChunk("How does she handle deadlines and pressure?"), "about-me:leadership-collaboration-and-deadlines");
  assert.equal(firstChunk("how does she work?"), "about-me:how-simran-likes-to-work");
});

test("interview-style questions get an answer in notes-only mode too", () => {
  const reply = notesAnswer("what does she do when she is stuck at something?", []);
  assert.equal(reply.mode, "sources");
  assert.match(reply.answer, /stuck/i);
});

test("questions about a named project are not routed to the About sections", () => {
  assert.match(firstChunk("What challenges did she face in EchoLens?"), /^echolens:/);
  assert.match(firstChunk("Tell me about her research on reinforcement learning"), /^about-me:achievements/);
});

test("general-knowledge questions get the 'I only know Simran' reply", () => {
  const ml = notesAnswer("what is machine learning?", []);
  assert.equal(ml.reason, "general");
  assert.match(ml.answer, /^I only know about Simran/);
  assert.match(ml.answer, /Self-Healing ML Agent/);
  const off = notesAnswer("what is the capital of France?", []);
  assert.equal(off.reason, "general");
  assert.match(off.answer, /projects, skills or how she works/);
});

test("project names and pronouns are not treated as general-knowledge questions", () => {
  for (const q of ["What is Bayaan?", "What is EchoLens?", "How does the smart helmet work?", "What is GraphRAG?", "how does it work?", "what is her email?"]) {
    assert.notEqual(notesAnswer(q, []).reason, "general", q);
  }
});

test("weakness questions get the areas-to-grow section", () => {
  assert.equal(firstChunk("What are her weaknesses?"), "about-me:simran-s-weaknesses-and-areas-to-grow");
  assert.equal(firstChunk("What areas does she need to improve on?"), "about-me:simran-s-weaknesses-and-areas-to-grow");
  assert.equal(notesAnswer("what is her biggest weakness?", []).mode, "sources");
});

test("everyday questions about Simran use the matching About section", () => {
  const cases = { "What internships has Simran done?": "about-me:experience", "Where has she interned?": "about-me:experience", "What do you build?": "about-me:what-simran-builds",
    "What's your tech stack?": "about-me:skills-and-tools", "Has she won any awards?": "about-me:achievements-and-papers" };
  for (const [question, id] of Object.entries(cases)) {
    const pre = preflight(question, []);
    assert.equal(pre.chunks?.[0]?.id, id, question);
  }
  // A question naming a project stays on that project.
  assert.ok(preflight("What is the tech stack of EchoLens?", []).chunks.every((c) => !c.id.startsWith("about-me:skills")));
});

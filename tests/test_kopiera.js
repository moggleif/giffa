// Krav: K42 i KRAV.md. Kör docs/kopiera.js mot en liten påhittad sida: node --test tests/*.js
"use strict";
const test = require("node:test");
const assert = require("node:assert");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const SKRIPT = fs.readFileSync(path.join(__dirname, "..", "docs", "kopiera.js"), "utf8");

function kor(clipboard) {
  const knapp = { hidden: true, textContent: "Kopiera", lyssnare: null,
    addEventListener(typ, fn) { this.lyssnare = fn; } };
  knapp.parentNode = { querySelector: () => ({ textContent: "Läs llms.txt. Vad planeras?" }) };
  const document = { querySelectorAll: () => [knapp] };
  const timers = [];
  vm.runInNewContext(SKRIPT, { document, navigator: { clipboard }, setTimeout: (fn) => timers.push(fn) });
  return { knapp, timers };
}

test("knappen syns och kopierar textens text", async () => {
  const kopierat = [];
  const { knapp, timers } = kor({ writeText: (t) => { kopierat.push(t); return Promise.resolve(); } });
  assert.strictEqual(knapp.hidden, false);
  knapp.lyssnare();
  await Promise.resolve();
  assert.deepStrictEqual(kopierat, ["Läs llms.txt. Vad planeras?"]);
  assert.strictEqual(knapp.textContent, "Kopierat");
  timers[0]();
  assert.strictEqual(knapp.textContent, "Kopiera");
});

test("utan urklipp syns ingen knapp", () => {
  assert.strictEqual(kor(undefined).knapp.hidden, true);
});

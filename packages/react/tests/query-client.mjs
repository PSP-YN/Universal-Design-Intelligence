import assert from "node:assert/strict";
import { QueryClient, hashQueryKey } from "../dist/QueryClient.js";

const client = new QueryClient();
assert.equal(hashQueryKey(["users", { b: 2, a: 1 }]), hashQueryKey(["users", { a: 1, b: 2 }]), "object key order is stable");

let calls = 0;
const options = { queryKey: ["users", 1], queryFn: async () => { calls += 1; return [{ id: 1 }]; }, staleTime: 10_000 };
const [first, second] = await Promise.all([client.fetchQuery(options), client.fetchQuery(options)]);
assert.deepEqual(first, [{ id: 1 }]);
assert.deepEqual(second, first);
assert.equal(calls, 1, "concurrent identical requests are deduplicated");
assert.equal(client.getSnapshot(["users", 1]).status, "success");
assert.equal(await client.fetchQuery(options).then((value) => value.length), 1);
assert.equal(calls, 1, "fresh cached result is reused");

client.setQueryData(["users", 1], (old) => [...old, { id: 2 }]);
assert.equal(client.getSnapshot(["users", 1]).data.length, 2);
client.invalidateQueries(["users"]);
assert.equal(client.getSnapshot(["users", 1]).updatedAt, 0);
assert.equal(client.getSnapshot(["users", 1]).data.length, 2, "invalidation retains stale data for continuity");

let attempts = 0;
const retried = await client.fetchQuery({
  queryKey: ["retry"],
  queryFn: async () => { attempts += 1; if (attempts < 3) throw new Error("temporary"); return "ok"; },
  retry: 2,
  retryDelay: 0,
});
assert.equal(retried, "ok");
assert.equal(attempts, 3);

let release;
const slow = client.fetchQuery({
  queryKey: ["race"],
  queryFn: () => new Promise((resolve) => { release = resolve; }),
});
client.cancelQueries(["race"]);
release("late response");
assert.equal(await slow, "late response");
await Promise.resolve();
assert.equal(client.getSnapshot(["race"]).status, "idle", "cancelled stale response cannot overwrite state");

let abortObserved = false;
const pending = client.fetchQuery({
  queryKey: ["abort"],
  queryFn: ({ signal }) => new Promise((resolve, reject) => {
    signal.addEventListener("abort", () => { abortObserved = true; reject(new DOMException("Aborted", "AbortError")); }, { once: true });
  }),
});
client.cancelQueries(["abort"]);
await assert.rejects(pending);
assert.equal(abortObserved, true);

const observed = new QueryClient();
let observerAbort = false;
const stopFirst = observed.subscribe(["observed"], () => {});
const stopSecond = observed.subscribe(["observed"], () => {});
const observedRequest = observed.fetchQuery({
  queryKey: ["observed"],
  queryFn: ({ signal }) => new Promise((resolve, reject) => {
    signal.addEventListener("abort", () => { observerAbort = true; reject(new DOMException("Aborted", "AbortError")); }, { once: true });
  }),
});
stopFirst();
assert.equal(observerAbort, false, "one remaining observer keeps shared work alive");
stopSecond();
await assert.rejects(observedRequest, { name: "AbortError" });
assert.equal(observerAbort, true, "last observer leaving aborts obsolete in-flight work");
assert.equal(observed.getSnapshot(["observed"]).status, "idle");

const bounded = new QueryClient({ maxEntries: 2 });
bounded.setQueryData(["a"], 1);
bounded.setQueryData(["b"], 2);
bounded.setQueryData(["c"], 3);
assert.equal(bounded.getSnapshot(["a"]).status, "idle", "oldest inactive cache entry is evicted at the configured bound");
assert.equal(bounded.getSnapshot(["c"]).data, 3);

client.removeQueries(["users"]);
assert.equal(client.getSnapshot(["users", 1]).status, "idle");
console.log("UDI QueryClient: 20 assertions passed.");

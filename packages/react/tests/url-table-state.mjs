import assert from "node:assert/strict";
import { parseTableUrlState, writeTableUrlState } from "../dist/useUrlTableState.js";

const options = { defaultPageSize: 25, pageSizes: [10, 25, 50], sortKeys: ["name", "createdAt"] };
assert.deepEqual(parseTableUrlState("?q=invoice&page=3&pageSize=50&sort=name&direction=descending", options), {
  query: "invoice", pageIndex: 2, pageSize: 50, sort: { key: "name", direction: "descending" },
});
assert.deepEqual(parseTableUrlState("?page=0&pageSize=999&sort=unknown&direction=ascending", options), {
  query: "", pageIndex: 0, pageSize: 25, sort: null,
});
assert.deepEqual(parseTableUrlState("?page=-2&pageSize=abc&sort=name&direction=sideways", options), {
  query: "", pageIndex: 0, pageSize: 25, sort: null,
});
assert.deepEqual(parseTableUrlState("?page=999999999999999999999", options).pageIndex, 0);
assert.deepEqual(parseTableUrlState("?search=hello&p=4&limit=10&by=createdAt&dir=ascending", {
  defaultPageSize: 25, pageSizes: [10, 25], sortKeys: ["createdAt"],
  paramNames: { query: "search", page: "p", pageSize: "limit", sort: "by", direction: "dir" },
}), { query: "hello", pageIndex: 3, pageSize: 10, sort: { key: "createdAt", direction: "ascending" } });

const source = new URL("https://example.test/projects?tenant=acme&keep=yes#details");
const updated = writeTableUrlState(source, {
  query: "open items", pageIndex: 2, pageSize: 50, sort: { key: "name", direction: "ascending" },
}, options);
assert.equal(updated.searchParams.get("tenant"), "acme");
assert.equal(updated.searchParams.get("keep"), "yes");
assert.equal(updated.searchParams.get("q"), "open items");
assert.equal(updated.searchParams.get("page"), "3");
assert.equal(updated.searchParams.get("pageSize"), "50");
assert.equal(updated.searchParams.get("sort"), "name");
assert.equal(updated.hash, "#details");
const cleared = writeTableUrlState(updated, { query: "", pageIndex: 0, pageSize: 25, sort: null }, options);
assert.equal(cleared.searchParams.has("q"), false);
assert.equal(cleared.searchParams.has("page"), false);
assert.equal(cleared.searchParams.has("pageSize"), false);
assert.equal(cleared.searchParams.has("sort"), false);
assert.equal(cleared.searchParams.get("tenant"), "acme");
assert.equal(source.searchParams.has("q"), false, "writer must not mutate input URL");
console.log("UDI URL table state: 17 assertions passed.");

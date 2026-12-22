import {test} from "node:test";import assert from "node:assert/strict";
import {rowsFrom,countLabel} from "./view.mjs";
test("client projection",()=>assert.deepEqual(rowsFrom({items:[{id:"A-01",name:"Sample",category:"tool",internal:"not displayed"}]}),[["A-01","Sample","tool"]]));
test("count label",()=>{assert.equal(countLabel(1),"1 result");assert.equal(countLabel(0),"0 results");});
test("invalid response rejected",()=>assert.throws(()=>rowsFrom({})));

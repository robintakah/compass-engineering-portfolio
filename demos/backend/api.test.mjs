import { test, before, after } from "node:test";
import assert from "node:assert/strict";
import { createApp } from "./server.mjs";
import { createDemoAuth } from "./auth.mjs";
import { createRepository, listAssets } from "./service.mjs";
let server, base, viewer, editor;
before(async()=>{
  server=createApp(); await new Promise(resolve=>server.listen(0,"127.0.0.1",resolve));
  base="http://127.0.0.1:"+server.address().port;
  for(const role of ["viewer","editor"]){
    const r=await fetch(base+"/demo/token",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({role})});
    assert.equal(r.status,200); const data=await r.json();
    if(role==="viewer") viewer=data.token; else editor=data.token;
  }
});
after(async()=>{if(server) await new Promise(resolve=>server.close(resolve));});
const request=(path,token,method="GET",data)=>fetch(base+path,{method,headers:{...(token?{Authorization:"Bearer "+token}:{}),...(data?{"Content-Type":"application/json"}:{})},...(data?{body:JSON.stringify(data)}:{})});
test("unauthenticated read rejected",async()=>assert.equal((await request("/api/assets")).status,401));
test("tampered token rejected",()=>{const a=createDemoAuth(),t=a.issue("viewer"); assert.equal(a.verify(t+"x"),null);});
test("viewer cannot create",async()=>assert.equal((await request("/api/assets",viewer,"POST",{id:"A-04",name:"Synthetic part",category:"tool"})).status,403));
test("bounded deterministic search and allowlist",async()=>{
  const r=await request("/api/assets?q=guide&limit=1",viewer); assert.equal(r.status,200);
  const b=await r.json(); assert.equal(b.total,2); assert.equal(b.items[0].id,"A-01"); assert.deepEqual(Object.keys(b.items[0]).sort(),["category","id","name"]);
});
test("invalid pagination rejected",async()=>assert.equal((await request("/api/assets?limit=26",viewer)).status,400));
test("editor creates valid asset and duplicates rejected",async()=>{
  const data={id:"A-04",name:"Synthetic part",category:"tool"};
  assert.equal((await request("/api/assets",editor,"POST",data)).status,201);
  assert.equal((await request("/api/assets",editor,"POST",data)).status,409);
});
test("extra fields rejected",async()=>assert.equal((await request("/api/assets",editor,"POST",{id:"A-05",name:"S",category:"tool",internalNote:"x"})).status,400));
test("repository service empty result",()=>assert.equal(listAssets(createRepository(),"no match").total,0));
test("invalid demo role rejected",async()=>assert.equal((await request("/demo/token",null,"POST",{role:"admin"})).status,400));
test("dashboard served locally",async()=>{const r=await request("/");assert.equal(r.status,200);assert.match(await r.text(),/Synthetic asset explorer/);});

import {rowsFrom,countLabel} from "/view.mjs";
const $=id=>document.getElementById(id);
let token="";
async function api(path,method="GET",data){
  const r=await fetch(path,{method,headers:{...(token?{Authorization:"Bearer "+token}:{}),...(data?{"Content-Type":"application/json"}:{})},...(data?{body:JSON.stringify(data)}:{})});
  const b=await r.json();if(!r.ok) throw Error(b.error??"Request failed");return b;
}
async function role(){token=""; token=(await api("/demo/token","POST",{role:$("role").value})).token;}
async function search(){const b=await api("/api/assets?q="+encodeURIComponent($("query").value));$("items").replaceChildren();for(const row of rowsFrom(b)){const tr=document.createElement("tr");for(const v of row){const td=document.createElement("td");td.textContent=v;tr.append(td);}$("items").append(tr);}$("status").textContent=countLabel(b.total);}
async function guarded(fn){try{await fn();}catch(e){$("status").textContent=e.message;}}
$("role").addEventListener("change",()=>guarded(async()=>{await role();await search();}));
$("search").addEventListener("submit",e=>{e.preventDefault();guarded(search);});
$("create").addEventListener("submit",e=>{e.preventDefault();guarded(async()=>{await api("/api/assets","POST",{id:$("asset-id").value,name:$("asset-name").value,category:$("category").value}); await search(); $("status").textContent="Fictional asset created.";});});
guarded(async()=>{await role();await search();});

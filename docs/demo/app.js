import {seedRecords,findAssets,createAsset} from "./model.js";
const $=id=>document.getElementById(id);
let records=seedRecords(),page=1;
const cap=s=>s[0].toUpperCase()+s.slice(1);
function status(text,kind="neutral") {
  $("message").textContent=text;
  $("message").dataset.kind=kind;
}
function render() {
  const result=findAssets(records,{query:$("query").value,category:$("category").value,sort:$("sort").value,page});
  page=result.page;
  $("total").textContent=String(records.length);
  $("matches").textContent=String(result.total);
  $("role-label").textContent=cap($("role").value);
  $("rows").replaceChildren();
  for(const item of result.items){
    const tr=document.createElement("tr");
    for(const field of ["id","name","category"]){
      const td=document.createElement("td");
      td.textContent=field==="category"?cap(item[field]):item[field];
      if(field==="id")td.className="asset-id";
      tr.append(td);
    }
    $("rows").append(tr);
  }
  if(!result.items.length){
    const tr=document.createElement("tr"),td=document.createElement("td");
    td.colSpan=3;td.textContent="No matching assets. Try a different search or clear filters.";
    td.className="empty";tr.append(td);$("rows").append(tr);
  }
  $("page-info").textContent=`Page ${result.page} of ${result.pages} · ${result.total} matching ${result.total===1?"record":"records"}`;
  $("previous").disabled=page<=1;$("next").disabled=page>=result.pages;
  $("permission").textContent=$("role").value==="editor"?"Editor simulation: valid fictional assets can be created.":"Viewer simulation: creation attempts will be rejected.";
}
function clearFilters(){$("query").value="";$("category").value="all";$("sort").value="name-asc";page=1;}
$("query").addEventListener("input",()=>{page=1;render();});
for(const id of ["category","sort"])$(id).addEventListener("change",()=>{page=1;render();});
$("clear").addEventListener("click",()=>{clearFilters();render();});
$("previous").addEventListener("click",()=>{if(page>1){page--;render();}});
$("next").addEventListener("click",()=>{page++;render();});
$("role").addEventListener("change",()=>{status("Switched to "+cap($("role").value)+" simulation.");render();});
$("create").addEventListener("submit",e=>{
  e.preventDefault();
  const id=$("asset-id").value.trim(),name=$("asset-name").value,category=$("asset-category").value;
  try{
    records=createAsset(records,$("role").value,{id,name,category});
    $("create").reset();clearFilters();$("query").value=id;render();
    status("Created "+id+" in this browser session. The new record is shown in the inventory.","success");
  }catch(err){status(err.message,"error");}
});
$("reset").addEventListener("click",()=>{records=seedRecords();$("role").value="viewer";$("create").reset();clearFilters();render();status("Demo reset to the original 12 fictional records.");});
render();

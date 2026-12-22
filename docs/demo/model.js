// Independent browser-only synthetic inventory. No authentication or network access.
export const CATEGORIES = Object.freeze(["book", "tool"]);
export const ROLES = Object.freeze(["viewer", "editor"]);
export const PAGE_SIZE = 5;
const SEED = Object.freeze([
  ["A-01","Fictional calibration guide","book"],
  ["A-02","Fictional measuring tool","tool"],
  ["A-03","Fictional project guide","book"],
  ["A-04","Synthetic data quality handbook","book"],
  ["A-05","Sample inspection gauge","tool"],
  ["A-06","Illustrative API reference","book"],
  ["A-07","Demo measuring tape","tool"],
  ["A-08","Fictional software testing guide","book"],
  ["A-09","Sample alignment instrument","tool"],
  ["A-10","Synthetic recovery handbook","book"],
  ["A-11","Example inspection tool","tool"],
  ["A-12","Fictional lab notebook","book"],
]);
export function seedRecords() { return SEED.map(([id,name,category])=>({id,name,category})); }
const project = ({id,name,category}) => ({id,name,category});
const cmp = (a,b) => a < b ? -1 : a > b ? 1 : 0;
export function findAssets(records, options={}) {
  const {query="",category="all",sort="name-asc",page=1,limit=PAGE_SIZE}=options;
  if (!Array.isArray(records) || typeof query!=="string" || query.length>80 ||
      !["all",...CATEGORIES].includes(category) || !["name-asc","name-desc","id-asc"].includes(sort) ||
      !Number.isInteger(page) || page<1 || page>1000 || !Number.isInteger(limit) || limit<1 || limit>25) {
    throw new Error("Invalid search options");
  }
  const term=query.trim().toLowerCase();
  const filtered=records.filter(r=>(category==="all"||r.category===category) && (r.name.toLowerCase().includes(term)||r.id.toLowerCase().includes(term)));
  filtered.sort((a,b)=>sort==="id-asc"?cmp(a.id,b.id):((sort==="name-desc"?-1:1)*cmp(a.name.toLowerCase(),b.name.toLowerCase())||cmp(a.id,b.id)));
  const pages=Math.max(1,Math.ceil(filtered.length/limit));
  const current=Math.min(page,pages);
  return {total:filtered.length,page:current,pages,items:filtered.slice((current-1)*limit,current*limit).map(project)};
}
export function createAsset(records,role,body) {
  if (!ROLES.includes(role)) throw new Error("Invalid demo role");
  if(role!=="editor") throw new Error("Viewer simulation: creation is restricted to Editor.");
  if (!Array.isArray(records) || !body || typeof body!=="object" || Array.isArray(body) ||
      Object.keys(body).some(k=>!["id","name","category"].includes(k)) ||
      typeof body.id!=="string" || !/^A-[0-9]{2,5}$/.test(body.id) ||
      typeof body.name!=="string" || !body.name.trim() || body.name.length>80 ||
      !CATEGORIES.includes(body.category)) throw new Error("Use an ID like A-13, a name of 1–80 characters and a listed category.");
  if(records.some(r=>r.id===body.id)) throw new Error("Duplicate asset ID.");
  if(records.length>=100) throw new Error("Demo limit reached. Reset to continue.");
  return [...records.map(project),project({id:body.id,name:body.name.trim(),category:body.category})];
}

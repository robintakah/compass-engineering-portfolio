const allowed = new Set(["tool", "book"]);
export function createRepository() {
  const records = [
    { id: "A-01", name: "Fictional calibration guide", category: "book", internalNote: "synthetic-only" },
    { id: "A-02", name: "Fictional measuring tool", category: "tool", internalNote: "synthetic-only" },
    { id: "A-03", name: "Fictional project guide", category: "book", internalNote: "synthetic-only" }
  ];
  return { list: () => records.map(x => ({...x})), add: x => records.push(x) };
}
const publicRecord = ({id, name, category}) => ({id, name, category});
export function listAssets(repo, query = "", page = 1, limit = 10) {
  if (typeof query !== "string" || query.length > 80 || !Number.isInteger(page) || page < 1 || page > 1000 || !Number.isInteger(limit) || limit < 1 || limit > 25) throw Error("invalid query");
  const term = query.trim().toLowerCase();
  const items = repo.list().filter(x => x.name.toLowerCase().includes(term))
    .sort((a,b) => a.name < b.name ? -1 : a.name > b.name ? 1 : a.id < b.id ? -1 : 1);
  return { total: items.length, page, items: items.slice((page - 1)*limit, page*limit).map(publicRecord) };
}
export function addAsset(repo, body) {
  if (!body || typeof body !== "object" || Array.isArray(body) || Object.keys(body).some(k=>!["id","name","category"].includes(k)) || !/^A-[0-9]{2,5}$/.test(body.id ?? "") || typeof body.name !== "string" || !body.name.trim() || body.name.length > 80 || !allowed.has(body.category)) throw Error("invalid asset");
  if (repo.list().some(x=>x.id===body.id)) throw Error("duplicate");
  const item = { id: body.id, name: body.name.trim(), category: body.category };
  repo.add(item);
  return publicRecord(item);
}

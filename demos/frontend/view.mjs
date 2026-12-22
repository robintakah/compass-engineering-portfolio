export function rowsFrom(result) {
  if (!result || !Array.isArray(result.items)) throw Error("Invalid response");
  return result.items.map(x=>[String(x.id),String(x.name),String(x.category)]);
}
export function countLabel(total) {
  if (!Number.isInteger(total)||total<0) throw Error("Invalid count");
  return total===1?"1 result":total+" results";
}

import { createServer } from "node:http";
import { readFile } from "node:fs/promises";
import { pathToFileURL } from "node:url";
import { createRepository, listAssets, addAsset } from "./service.mjs";
import { createDemoAuth } from "./auth.mjs";
const response = (res,status,payload) => {
  res.writeHead(status,{"Content-Type":"application/json; charset=utf-8","Cache-Control":"no-store","X-Content-Type-Options":"nosniff"});
  res.end(JSON.stringify(payload));
};
async function body(req) {
  if (!/^application\/json(?:;|$)/i.test(req.headers["content-type"]??"")) throw Error("invalid media");
  let data = "";
  for await (const chunk of req) {
    data += chunk.toString();
    if (Buffer.byteLength(data)>4096) throw Error("body too large");
  }
  return JSON.parse(data);
}
export function createApp() {
  const repo = createRepository(), auth = createDemoAuth();
  const staticFiles = {"/":["index.html","text/html"],"/view.mjs":["view.mjs","text/javascript"],"/dashboard.mjs":["dashboard.mjs","text/javascript"],"/style.css":["style.css","text/css"]};
  return createServer(async(req,res)=>{
    try {
      const url = new URL(req.url??"/","http://localhost");
      // Only local reviewers may issue demo roles; deliberately not real identity authentication.
      if (req.method==="GET" && staticFiles[url.pathname] && Object.hasOwn(staticFiles,url.pathname)) {
        const [file,type] = staticFiles[url.pathname];
        const content = await readFile(new URL("../frontend/"+file,import.meta.url));
        res.writeHead(200,{"Content-Type":type+"; charset=utf-8","X-Content-Type-Options":"nosniff","Content-Security-Policy":"default-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'"}); return res.end(content);
      }
      if (req.method==="POST" && url.pathname==="/demo/token") {
        const payload = await body(req);
        return response(res,200,{token:auth.issue(payload.role)});
      }
      if (url.pathname!=="/api/assets") return response(res,404,{error:"not found"});
      const role = auth.verify((req.headers.authorization??"").replace(/^Bearer /,""));
      if (!role) return response(res,401,{error:"unauthorized"});
      if (req.method==="GET") return response(res,200,listAssets(repo,url.searchParams.get("q")??"",Number(url.searchParams.get("page")??1),Number(url.searchParams.get("limit")??10)));
      if (req.method==="POST") {
        if (role!=="editor") return response(res,403,{error:"forbidden"});
        return response(res,201,addAsset(repo,await body(req)));
      }
      return response(res,405,{error:"method not allowed"});
    } catch (err) {
      return response(res,err.message==="duplicate"?409:400,{error:err.message==="duplicate"?"duplicate":"invalid request"});
    }
  });
}
if (process.argv[1] && pathToFileURL(process.argv[1]).href===import.meta.url) {
  createApp().listen(8080,"127.0.0.1",()=>console.log("Synthetic reference: http://127.0.0.1:8080"));
}

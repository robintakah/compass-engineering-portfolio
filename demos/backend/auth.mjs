import { createHmac, randomBytes, timingSafeEqual } from "node:crypto";
const enc = obj => Buffer.from(JSON.stringify(obj)).toString("base64url");
export function createDemoAuth() {
  const key = randomBytes(32);
  const sign = text => createHmac("sha256",key).update(text).digest("base64url");
  const header = enc({alg:"HS256",typ:"JWT"});
  return {
    issue(role) {
      if (!["viewer","editor"].includes(role)) throw Error("invalid role");
      const data = enc({role,iss:"local-demo",aud:"local-assets",exp:Math.floor(Date.now()/1000)+300});
      const unsigned = header+"."+data;
      return unsigned+"."+sign(unsigned);
    },
    verify(token) {
      if (typeof token !== "string" || token.length>2048) return null;
      try {
        const parts = token.split(".");
        if (parts.length!==3 || parts[0]!==header) return null;
        const expected = Buffer.from(sign(parts[0]+"."+parts[1]));
        const actual = Buffer.from(parts[2]);
        if (expected.length!==actual.length || !timingSafeEqual(expected,actual)) return null;
        const p = JSON.parse(Buffer.from(parts[1],"base64url"));
        if (p.iss!=="local-demo" || p.aud!=="local-assets" || !Number.isInteger(p.exp) || p.exp<=Date.now()/1000 || !["viewer","editor"].includes(p.role)) return null;
        return p.role;
      } catch { return null; }
    }
  };
}

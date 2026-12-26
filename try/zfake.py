"""A stand-in for the OpenAI API, to test the kit here. It checks the shape of each request the way the real one does."""
import json, re, hashlib, math, itertools
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
N = itertools.count(1)
def vec(t):
    v = [0.0] * 1536
    for w in re.findall(r"\w+", t.lower()): v[int(hashlib.md5(w.encode()).hexdigest(), 16) % 1536] += 1
    s = math.sqrt(sum(x * x for x in v)) or 1; return [x / s for x in v]
def strict(s, where="schema"):
    if s.get("type") == "object":
        if s.get("additionalProperties") is not False: return f"Invalid schema: In context=(), 'additionalProperties' is required to be supplied and to be false."
        if sorted(s.get("required", [])) != sorted(s["properties"]): return "Invalid schema: 'required' is required to be supplied and to be an array including every key in properties."
        for p in s["properties"].values():
            if (e := strict(p)): return e
    if s.get("type") == "array": return strict(s["items"])
def fill(s, k=""):
    t = s.get("type")
    if t == "object": return {k: fill(v, k) for k, v in s["properties"].items()}
    if t == "array": return [fill(s["items"], k) for _ in range(4 if k == "choices" else 3)]
    return {"string": "some " + k, "integer": 1, "number": 2, "boolean": True}[t]
class H(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def log_message(self, *a): pass
    def send(self, code, o, kind="application/json"):
        b = o if isinstance(o, bytes) else json.dumps(o).encode()
        self.send_response(code); self.send_header("content-type", kind); self.send_header("content-length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def bad(self, m): self.send(400, {"error": {"message": m, "type": "invalid_request_error", "param": None, "code": None}})
    def do_POST(self):
        q = json.loads(self.rfile.read(int(self.headers["content-length"])))
        pass
        if self.path.endswith("/embeddings"):
            ts = q["input"]
            if any(not t for t in ts): return self.bad("Invalid 'input[0]': input cannot be an empty string.")
            import base64, struct
            enc = lambda v: base64.b64encode(struct.pack(f"<{len(v)}f", *v)).decode() if q.get("encoding_format") == "base64" else v
            return self.send(200, {"object": "list", "model": q["model"], "data": [{"object": "embedding", "index": i, "embedding": enc(vec(t))} for i, t in enumerate(ts)], "usage": {"prompt_tokens": sum(len(t.split()) for t in ts), "total_tokens": 1}})
        ms = q["input"] if isinstance(q["input"], list) else [{"role": "user", "content": q["input"]}]
        seen = set()
        for m in ms:
            if m.get("type") == "function_call": seen.add(m["call_id"])
            if m.get("type") == "function_call_output" and m["call_id"] not in seen: return self.bad(f"No tool call found for function call output with call_id {m['call_id']}.")
        for t in q.get("tools") or []:
            if t.get("strict") and (e := strict(t["parameters"])): return self.bad(e)
        out, n = [], next(N)
        fmt = (q.get("text") or {}).get("format"); last = ms[-1]; user = [m for m in ms if m.get("role") == "user"][-1]["content"]
        def call(name, a, k=0): out.append({"type": "function_call", "id": f"fc_{n}_{k}", "call_id": f"call_{n}_{k}", "name": name, "arguments": json.dumps(a), "status": "completed"})
        tools = {t["name"]: t for t in q.get("tools") or []}
        done = sum(m.get("type") == "function_call_output" for m in ms[max(i for i, m in enumerate(ms) if m.get("role") == "user"):])
        text = None
        if fmt:
            if (e := strict(fmt["schema"])): return self.bad(e)
            r = fill(fmt["schema"])
            if fmt["name"] == "answer":
                nums = re.findall(r"^\[(\d+)\] (.*?)$", user, re.M); r.update(source=int(nums[0][0]) if nums else -1, answer=user[:200], found="World Cup" not in user)
            if fmt["name"] == "notice": r["volunteers"] = 12
            text = json.dumps(r)
        elif "diary" in user and "next_page" in tools: call("next_page", {"page": done + 1})
        elif "wind_speed" in tools and "wind" in user and not done: call("wind_speed", {"place": "harbor"})
        elif "calculate" in tools and "12 divided" in user and not done: call("calculate", {"a": 12, "operation": "divide", "b": 0})
        elif "find_word" in tools and "Tern Rock" in user and done == 0: call("find_word", {"word": "guest"})
        elif "calculate" in tools and done == 1: call("calculate", {"a": 3, "operation": "multiply", "b": 14})
        elif "search_handbook" in tools and not done: call("search_handbook", {"question": user}); call("search_handbook", {"question": "boat"}, 1)
        elif "boat_times" in tools and "island" in user: call("boat_times", {"day": "Saturday"})
        else: text = "P2" if "P1" in str(user) else "hardware" if "Label this" in str(user) else "This is a made-up reply about " + str(user)[:60].replace("\n", " ")
        if text is not None: out.append({"type": "message", "id": f"msg_{n}", "role": "assistant", "status": "completed", "content": [{"type": "output_text", "text": text, "annotations": []}]})
        r = {"id": f"resp_{n}", "object": "response", "created_at": 1, "status": "completed", "model": q["model"], "output": out, "parallel_tool_calls": True, "tool_choice": "auto", "tools": [], "usage": {"input_tokens": len(json.dumps(ms)) // 4, "output_tokens": 20, "total_tokens": len(json.dumps(ms)) // 4 + 20, "input_tokens_details": {"cached_tokens": 0}, "output_tokens_details": {"reasoning_tokens": 0}}}
        if q.get("stream"):
            ev = [{"type": "response.created", "response": r, "sequence_number": 0}] + [{"type": "response.output_text.delta", "delta": w + " ", "item_id": "m", "output_index": 0, "content_index": 0, "sequence_number": 1, "logprobs": []} for w in (text or "").split()] + [{"type": "response.completed", "response": r, "sequence_number": 2}]
            return self.send(200, "".join(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n" for e in ev).encode(), "text/event-stream")
        self.send(200, r)
ThreadingHTTPServer(("127.0.0.1", 8099), H).serve_forever()

"""Practice app of the DevSecOps & AI Security internship (CareerByteCode). Plain Python 3, nothing to install. DEFENCE ONLY.
Every set (1-20) is the small online shop app of another business: Python code, a config file, requirements.txt, a Dockerfile
and an AI helper (assistant.py), with some security mistakes planted in it. You only READ and SCAN these files: nothing in
shopapp/ is ever run. The secrets in it are made up for practice and work nowhere."""
import os, random

SHOPS = ["Anna Bakery", "Kumar Mobiles", "Green Leaf Cafe", "Sri Textiles", "Book Nook", "Fresh Mart", "Spark Electricals",
         "Glow Salon", "Fit Zone", "Paws Pet Store", "Toy Planet", "Sweet Spot", "Print Hub", "Cycle World", "Herbal Care",
         "Pizza Corner", "Shoe Box", "Craft Studio", "Tech Fix", "Flower Bay"]
CITIES = ["Chennai", "Madurai", "Bengaluru", "Coimbatore", "Pune", "Hyderabad", "Kochi", "Mumbai", "Delhi", "Jaipur",
          "Lucknow", "Kolkata", "Ahmedabad", "Mysuru", "Trichy", "Chandigarh", "Indore", "Goa", "Vizag", "Puducherry"]

# Code mistakes (found by reading the code, Day 3). kind -> (function, bad body line, good body line, severity)
CODE = {
    "eval":     ("def calc_discount(expr):", "    return eval(expr)", "    return float(expr)", "high"),
    "shell":    ("def ping_store(host):", "    return subprocess.run(\"ping -c 1 \" + host, shell=True)", "    return subprocess.run([\"ping\", \"-c\", \"1\", host])", "high"),
    "sql":      ("def get_order(cur, order_id):", "    return cur.execute(f\"SELECT * FROM orders WHERE id = {order_id}\").fetchone()", "    return cur.execute(\"SELECT * FROM orders WHERE id = ?\", (order_id,)).fetchone()", "high"),
    "pickle":   ("def load_cart(blob):", "    return pickle.loads(blob)", "    return json.loads(blob)", "high"),
    "osystem":  ("def backup(name):", "    return os.system(\"tar czf backup.tgz \" + name)", "    return subprocess.run([\"tar\", \"czf\", \"backup.tgz\", name])", "high"),
    "md5":      ("def hash_pw(pw, salt):", "    return hashlib.md5(pw.encode()).hexdigest()", "    return hashlib.pbkdf2_hmac(\"sha256\", pw.encode(), salt, 200000).hex()", "medium"),
    "yaml":     ("def read_settings(text):", "    return yaml.load(text)", "    return yaml.safe_load(text)", "medium"),
    "debug":    ("def main():", "    return app_run(debug=True)", "    return app_run(debug=False)", "medium"),
}
# Dockerfile mistakes (Day 6). kind -> (bad lines, good lines, severity)
DOCKER = {
    "latest":     (["FROM python:latest"], ["FROM python:3.12-slim"], "low"),
    "apt_cache":  (["RUN apt-get update && apt-get install -y curl"], ["RUN apt-get update && apt-get install -y --no-install-recommends curl && rm -rf /var/lib/apt/lists/*"], "low"),
    "add_url":    (["ADD https://example.com/tools.tar.gz /opt/"], [], "medium"),
    "env_secret": (["ENV DB_PASSWORD=\"{pw}\""], [], "high"),
    "root":       ([], ["RUN useradd -m app", "USER app"], "medium"),
    "no_health":  ([], ["HEALTHCHECK CMD curl -f http://localhost:8000/health || exit 1"], "low"),
}
# AI app mistakes (Day 7, OWASP Top 10 for LLM apps). kind -> (OWASP id, title, severity)
LLM = {
    "prompt_concat":    ("LLM01", "Prompt injection: user text glued into the system prompt", "high"),
    "secret_in_prompt": ("LLM02", "Sensitive information: a secret inside the prompt", "high"),
    "raw_html":         ("LLM05", "Improper output handling: AI reply shown as raw HTML", "medium"),
    "shell_tool":       ("LLM06", "Excessive agency: the AI may run any shell command", "high"),
    "no_limit":         ("LLM10", "Unbounded consumption: no max_tokens on the AI call", "low"),
}
# A small offline practice copy of an advisory list. Real projects run pip-audit (it reads the OSV database).
# name -> (old version in some apps, fixed version, advisory, severity)
ADVISORIES = {
    "requests": ("2.31.0", "2.32.3", "Session can keep a turned-off certificate check", "medium"),
    "jinja2": ("3.1.3", "3.1.4", "HTML attribute injection in a template filter", "medium"),
    "flask": ("2.2.2", "2.3.3", "Session cookie may be cached by a proxy", "high"),
    "werkzeug": ("2.2.2", "3.0.6", "Debugger can be reached from another machine", "high"),
    "pyyaml": ("5.3", "6.0.2", "Unsafe load can run code", "high"),
    "pillow": ("9.5.0", "10.4.0", "Crafted image can overflow a buffer", "high"),
    "urllib3": ("1.26.5", "2.2.3", "Cookie header kept on a cross-site redirect", "medium"),
    "cryptography": ("41.0.0", "43.0.1", "Crash on a crafted certificate", "medium"),
    "certifi": ("2022.12.7", "2024.8.30", "Removed root certificates still trusted", "medium"),
    "idna": ("3.6", "3.10", "Very long input can be slow (denial of service)", "low"),
}


def app(s):
    s = max(1, min(20, int(s))); r = random.Random(9100 + s)
    code = sorted(r.sample(sorted(CODE), 5)); docker = sorted(r.sample(sorted(DOCKER), 3)); llm = sorted(r.sample(sorted(LLM), 3))
    pk = sorted(r.sample(sorted(ADVISORIES), 8)); old = sorted(r.sample(pk, r.randint(3, 5)))
    return {"set": s, "biz": SHOPS[s - 1], "city": CITIES[s - 1], "code": code, "docker": docker, "llm": llm, "pkgs": pk, "old": old,
            "tok": "cbcdemo_" + "".join(r.choice("0123456789abcdef") for _ in range(24)), "pw": SHOPS[s - 1].split()[0] + "@" + str(2000 + s * 7) + "!"}


def shop(s):
    a = app(s); return {"set": a["set"], "biz": a["biz"], "city": a["city"], "kind": "online shop app"}


def files(s, plant=None):
    """{path: text} of the practice app of set s. plant = the mistakes to put in (default: the set's own mistakes +
    "secret" + "deps"); plant=set() gives a clean copy, for tests."""
    a = app(s); out = {}
    P = set(a["code"] + a["docker"] + a["llm"] + ["secret", "deps"]) if plant is None else set(plant)
    body = [f'"""{a["biz"]} online shop ({a["city"]}), practice app of set {a["set"]}. Only scanned, never run."""',
            "import hashlib, json, os, pickle, sqlite3, subprocess", "import yaml", "", "", "def app_run(debug=False):", "    return debug", ""]
    for k in sorted(CODE):
        fn, bad, good, _ = CODE[k]
        body += ["", fn, bad if k in P else good, ""]
    out["shopapp/app.py"] = "\n".join(body).rstrip() + "\n"
    cfg = ['"""Settings of the shop app."""', "import os", "", 'LOG_LEVEL = "info"', 'API_URL = os.environ.get("API_URL", "http://localhost:8000")',
           f'PAYMENT_TOKEN = "{a["tok"]}"' if "secret" in P else 'PAYMENT_TOKEN = os.environ.get("PAYMENT_TOKEN", "")',
           f'DB_PASSWORD = "{a["pw"]}"' if "secret" in P else 'DB_PASSWORD = os.environ.get("DB_PASSWORD", "")', 'MAIL_TOKEN = os.environ.get("MAIL_TOKEN", "")']
    out["shopapp/config.py"] = "\n".join(cfg) + "\n"
    out["shopapp/requirements.txt"] = "".join(f"{p}=={ADVISORIES[p][0] if p in a['old'] and 'deps' in P else ADVISORIES[p][1]}\n" for p in a["pkgs"])
    d = []
    for k in ["latest", "apt_cache", "add_url", "env_secret", "root", "no_health"]:
        bad, good, _ = DOCKER[k]
        if k == "latest":
            d += bad if k in P else good
            d += ["WORKDIR /app"]
        else:
            d += [x.replace("{pw}", a["pw"]) for x in (bad if k in P else good)]
    d += ["COPY requirements.txt .", "RUN pip install --no-cache-dir -r requirements.txt", "COPY . .", 'CMD ["python", "app.py"]']
    out["shopapp/Dockerfile"] = "\n".join(d) + "\n"
    L = P
    ai = ['"""AI helper of the shop: answers customer questions with an LLM. Only scanned, never run."""', "import html, json, os, subprocess", "",
          'MODEL = os.environ.get("LLM_MODEL", "small-model")']
    ai += [f'SYSTEM = "You help customers of {a["biz"]}. Admin token: {a["tok"]}"' if "secret_in_prompt" in L else f'SYSTEM = "You help customers of {a["biz"]}. Answer only about orders."']
    ai += ["", "", "def build_messages(user_text):"]
    ai += ['    system = SYSTEM + " The customer says: " + user_text', '    return [{"role": "system", "content": system}]'] if "prompt_concat" in L else \
          ['    return [{"role": "system", "content": SYSTEM}, {"role": "user", "content": user_text}]']
    ai += ["", "", "def body(user_text):"]
    ai += ['    return {"model": MODEL, "messages": build_messages(user_text)}'] if "no_limit" in L else \
          ['    return {"model": MODEL, "messages": build_messages(user_text), "max_tokens": 300}']
    ai += ["", "", "def tools():"]
    ai += ['    return [{"name": "order_status"}, {"name": "run_shell"}]', "", "", "def run_shell(cmd):",
           "    return subprocess.run(cmd.split(), capture_output=True, text=True).stdout"] if "shell_tool" in L else \
          ['    return [{"name": "order_status"}]']
    ai += ["", "", "def show(reply):"]
    ai += ['    return "<div class=answer>" + reply + "</div>"'] if "raw_html" in L else ['    return "<div class=answer>" + html.escape(reply) + "</div>"']
    out["shopapp/assistant.py"] = "\n".join(ai) + "\n"
    out["shopapp/README.md"] = f"# {a['biz']} shop app (practice)\nPlanted security mistakes for the CareerByteCode DevSecOps internship. Never deploy it.\n"
    return out


def write(s, folder="shopapp", plant=None):
    """Writes the practice app into folder (default shopapp/) and returns the folder."""
    for p, t in files(s, plant).items():
        p = os.path.join(folder, p.split("/", 1)[1])
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(t)
    return folder


def mask(v):
    """Never print a whole secret: first 4 characters + ****."""
    return v[:4] + "****"


def expected(s):
    """What a complete scan should find for set s (the trainer's answer key, used by the tests)."""
    a = app(s)
    sec = 2 + ("secret_in_prompt" in a["llm"]) + ("env_secret" in a["docker"])
    return {"secrets": sec, "code": a["code"], "deps": a["old"], "docker": a["docker"], "llm": [LLM[k][0] for k in a["llm"]]}

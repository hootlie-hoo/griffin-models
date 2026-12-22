"""Copy the model files listed in MODELS from Hugging Face into this repo, one folder each, with a manifest."""
import hashlib, json, os, sys, urllib.request

MODELS = ["Qwen3-1.7B-q4f16_1-MLC", "Qwen3-1.7B-q4f32_1-MLC", "Qwen3-0.6B-q4f16_1-MLC", "Qwen3-0.6B-q4f32_1-MLC"]
# One file out of a larger repo: folder here -> (source repo, file)
GGUF = {"Qwen3-0.6B-Q4_K_M-GGUF": ("unsloth/Qwen3-0.6B-GGUF", "Qwen3-0.6B-Q4_K_M.gguf"),
        "Qwen3-1.7B-Q4_K_M-GGUF": ("unsloth/Qwen3-1.7B-GGUF", "Qwen3-1.7B-Q4_K_M.gguf"),
        "Qwen3.5-2B-Q4_K_M-GGUF": ("unsloth/Qwen3.5-2B-GGUF", "Qwen3.5-2B-Q4_K_M.gguf")}
MODELS += GGUF
PART = 90 * 1024 * 1024  # GitHub refuses files over 100 MB
SKIP = {".gitattributes", "README.md"}
HF = "https://huggingface.co/"


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "model-copy"}), timeout=300) as r:
        return r.read()


def copy(name):
    repo, only = GGUF.get(name, (f"mlc-ai/{name}", None))
    info = json.loads(get(f"{HF}api/models/{repo}?blobs=true"))
    rev, files = info["sha"], []
    os.makedirs(name, exist_ok=True)
    for f in info["siblings"]:
        n = f["rfilename"]
        if n in SKIP or (only and n != only):
            continue
        data = get(f"{HF}{repo}/resolve/{rev}/{n}")
        sha = hashlib.sha256(data).hexdigest()
        want = (f.get("lfs") or {}).get("sha256")
        if (want and want != sha) or (f.get("size") is not None and f["size"] != len(data)):
            sys.exit(f"{name}/{n}: does not match Hugging Face")
        parts = [n] if len(data) <= PART else [f"{n}.part{i}" for i in range(-(-len(data) // PART))]
        for i, p in enumerate(parts):
            with open(f"{name}/{p}", "wb") as out:
                out.write(data[i * PART:(i + 1) * PART])
        files.append({"name": n, "size": len(data), "sha256": sha, "parts": parts,
                      "part_sha256": [hashlib.sha256(data[i * PART:(i + 1) * PART]).hexdigest() for i in range(len(parts))]})
        print(name, n, len(data), "hash checked" if want else "size checked", flush=True)
    if not files:
        sys.exit(f"{name}: nothing to copy")
    with open(f"{name}/manifest.json", "w") as out:
        json.dump({"source": f"{HF}{repo}", "revision": rev, "files": files}, out, indent=1)


if __name__ == "__main__":
    if sys.argv[1] == "license":
        open("LICENSE", "wb").write(get(HF + "Qwen/Qwen3-1.7B/resolve/main/LICENSE"))
    elif sys.argv[1] == "name":
        print(MODELS[int(sys.argv[2])])
    else:
        copy(MODELS[int(sys.argv[1])])

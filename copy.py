"""Copy the model files listed in MODELS from Hugging Face into this repo, one folder each, with a manifest."""
import hashlib, json, os, sys, urllib.request

MODELS = ["Qwen3-1.7B-q4f16_1-MLC", "Qwen3-1.7B-q4f32_1-MLC", "Qwen3-0.6B-q4f16_1-MLC", "Qwen3-0.6B-q4f32_1-MLC"]
PART = 90 * 1024 * 1024  # GitHub refuses files over 100 MB
SKIP = {".gitattributes", "README.md"}
HF = "https://huggingface.co/"


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "model-copy"}), timeout=300) as r:
        return r.read()


def copy(name):
    info = json.loads(get(f"{HF}api/models/mlc-ai/{name}?blobs=true"))
    rev, files = info["sha"], []
    os.makedirs(name, exist_ok=True)
    for f in info["siblings"]:
        n = f["rfilename"]
        if n in SKIP:
            continue
        data = get(f"{HF}mlc-ai/{name}/resolve/{rev}/{n}")
        sha = hashlib.sha256(data).hexdigest()
        want = (f.get("lfs") or {}).get("sha256")
        if (want and want != sha) or (f.get("size") is not None and f["size"] != len(data)):
            sys.exit(f"{name}/{n}: does not match Hugging Face")
        parts = [n] if len(data) <= PART else [f"{n}.part{i}" for i in range(-(-len(data) // PART))]
        for i, p in enumerate(parts):
            with open(f"{name}/{p}", "wb") as out:
                out.write(data[i * PART:(i + 1) * PART])
        files.append({"name": n, "size": len(data), "sha256": sha, "parts": parts})
        print(name, n, len(data), "hash checked" if want else "size checked", flush=True)
    with open(f"{name}/manifest.json", "w") as out:
        json.dump({"source": f"{HF}mlc-ai/{name}", "revision": rev, "files": files}, out, indent=1)


if __name__ == "__main__":
    if sys.argv[1] == "license":
        open("LICENSE", "wb").write(get(HF + "Qwen/Qwen3-1.7B/resolve/main/LICENSE"))
    elif sys.argv[1] == "name":
        print(MODELS[int(sys.argv[2])])
    else:
        copy(MODELS[int(sys.argv[1])])

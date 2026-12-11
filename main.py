import os

TEXT = "I expect Bitcoin to end 2027 below $100,000: AI agents will trade it nonstop but own almost none, so fear, greed, and ETF flows keep price in human hands."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()

import os

rename_map = {
    "Figure1.html": "figure1-embedding-matrix.html",
    "Figure2.html": "figure2-qkv-projection.html",
    "Figure3.html": "figure3-q-scoring-v-blend.html",
    "Figure4.html": "figure4-causal-mask.html",
    "Figure5.html": "figure5-gqa.html",
    "Figure6.html": "figure6-attention-weights.html",
    "Figure7.html": "figure7-weighted-average.html",
    "Figure8.html": "figure8-transformer-block.html",
    "Figure9.html": "figure9-prediction-head.html",
    "Figure10.html": "figure10-autoregressive-generation.html",
}

for old, new in rename_map.items():
    if os.path.exists(old):
        os.rename(old, new)
        print(f"✅ {old} → {new}")
    else:
        print(f"⚠️  Not found: {old}")
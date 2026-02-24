from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import numpy as np

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/wave")
def generate_wave(t: float = 0.0, score: int = 50, noise: float = 0.0):
    grid_size = 30
    # 空間のスケールを設定（-10 から 10 の範囲の部屋）
    x = np.linspace(-10, 10, grid_size)
    y = np.linspace(-10, 10, grid_size)
    xx, yy = np.meshgrid(x, y)

    # 空間の中心からの距離 r を計算（音源が中央にある想定）
    r = np.sqrt(xx**2 + yy**2)

    # スコア（自己投資・目標達成・早起き）が高いほど、波のエネルギー（振幅）が高まる
    energy = 1.0 + (score / 100.0)
    
    # ---------------------------------------------------------
    # 建築音響シミュレーション・モデル
    # 1. 直接波 (Direct Wave): 中央から広がる波紋（距離 r に応じて減衰）
    # 2. 定在波 (Standing Wave): 部屋の固有振動（空間全体がうねる波）
    # ---------------------------------------------------------
    
    # 直接波： Z = A * sin(k*r - w*t) / (r + 1)
    direct_wave = (np.sin(r * energy - t * 2.0) / (r * 0.3 + 1.0)) * 2.5
    
    # 定在波： 空間全体がゆっくりと呼吸するように上下する
    standing_wave = np.sin(xx * 0.4) * np.cos(yy * 0.4) * np.sin(t * 0.5) * energy
    
    # 2つの波の重ね合わせ（干渉）
    z = direct_wave + standing_wave

    # ノイズ（浪費）が多い場合、空間の反響に「乱反射（高周波の散乱）」を加える
    if noise > 0:
        z += np.random.normal(0, noise * 0.8, z.shape)
    
    return {
        "grid_size": grid_size,
        "z_values": z.flatten().tolist()
    }

@app.get("/")
def read_root():
    return {"status": "SYSTEM ONLINE", "module": "Advanced Acoustic Simulator"}


DEMO={"material":"PLA","flow_percent":100,"expected_mm":{"x":20,"y":20,"z":20},"measured_mm":{"x":20.24,"y":19.9,"z":20.1},"temp_tower":[{"temp_c":190,"score":72},{"temp_c":200,"score":88},{"temp_c":210,"score":94},{"temp_c":220,"score":81}]}
def analyze(data):
    exp,meas=data.get("expected_mm"),data.get("measured_mm")
    if not exp or not meas: raise ValueError("expected_mm and measured_mm required")
    axes={}
    for a in ("x","y","z"):
        e,m=float(exp[a]),float(meas[a])
        if e<=0 or m<=0: raise ValueError("dimensions must be positive")
        axes[a]={"expected":e,"measured":m,"error_percent":round((m-e)/e*100,2)}
    mean_abs=round(sum(abs(v["error_percent"]) for v in axes.values())/3,2)
    ratio=sum(float(exp[a])/float(meas[a]) for a in axes)/3
    flow=float(data.get("flow_percent",100)); rec_flow=round(flow*ratio,2)
    shrinkage=round((1-ratio)*100,2)
    tower=data.get("temp_tower") or []
    best=max(tower,key=lambda t:float(t["score"])) if tower else None
    score=round(max(0.0,100-mean_abs*9),2)
    metrics=[{"label":"mean abs error %","value":mean_abs},{"label":"shrinkage %","value":shrinkage},{"label":"recommended flow %","value":rec_flow},{"label":"best temp C","value":int(best["temp_c"]) if best else 0},{"label":"score","value":score}]
    return {"agent":"ara1690","count":3+len(tower),"score":score,"material":data.get("material","unknown"),"axes":axes,"mean_abs_error_percent":mean_abs,"shrinkage_percent":shrinkage,"recommended_flow_percent":rec_flow,"best_temp_c":int(best["temp_c"]) if best else None,"metrics":metrics,"notes":["recommended flow = current flow * mean(expected/measured)"]}

def grafico_svg():
    r=analyze(DEMO); mx=max([abs(m["value"]) for m in r["metrics"]]+[1]); bars=""
    for i,m in enumerate(r["metrics"]):
        w=max(4,abs(m["value"])/mx*420); y=70+i*52
        bars+=f'<text x="30" y="{y+18}" fill="#dbeafe" font-size="15">{m["label"]}</text><rect x="230" y="{y}" width="{w:.1f}" height="26" rx="8" fill="#fb923c"/><text x="{240+w:.1f}" y="{y+18}" fill="#fff" font-size="15">{m["value"]}</text>'
    h=90+len(r["metrics"])*52
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="760" height="{h}" viewBox="0 0 760 {h}"><rect width="760" height="{h}" rx="24" fill="#0b1220"/><text x="30" y="42" fill="#fff" font-size="24" font-family="sans-serif">3D Printing Science Lab — demo</text>{bars}</svg>\n'

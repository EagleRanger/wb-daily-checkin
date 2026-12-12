import json, math, os
from pathlib import Path
ROOT=Path(os.environ.get('WB_CHECKIN_HOME') or Path(os.environ.get('LOCALAPPDATA') or Path.home())/'WB-Daily-Checkin')
CONFIG=ROOT/'wb_points_config.json'
LEGACY=Path(__file__).resolve().parent/'wb_points_config.json'
NAMES=('avatar','checkin_menu','checkin_btn','close_popup')
def validate(cfg):
    if not isinstance(cfg,dict):raise ValueError('配置须为对象')
    for key in NAMES+('_window_size',):
        pair=cfg.get(key)
        if not isinstance(pair,list) or len(pair)!=2 or not all(type(x) in (int,float) and math.isfinite(x) for x in pair):
            raise ValueError('缺失或非法坐标 / 尺寸 '+key)
        if key=='_window_size':
            if not all(type(x) is int and x>0 for x in pair):raise ValueError('请重新校准窗口尺寸')
        elif not all(0<=x<1 for x in pair):raise ValueError('坐标越界 '+key)
    return cfg
def load():
    p=CONFIG if CONFIG.exists() else LEGACY
    return validate(json.loads(p.read_text(encoding='utf-8-sig')))
def check_size(cfg,w,h):
    if w<1 or h<1 or any(abs(x-y)*10>y for x,y in zip((w,h),cfg['_window_size'])):
        raise ValueError('窗口尺寸偏差超过 10%，请重新校准')

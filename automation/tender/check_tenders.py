#!/usr/bin/env python3
"""
政府標案監控腳本 v1.0
監控：國防部、捷運局、台電、中油
金額：100萬以下
"""

import requests
from datetime import datetime
import json
import os
import sys

# 設定
CONFIG = {
    "org_codes": {
        "國防部": "3AA100",
        "捷運局": "3.27",  # 台北捷運
        "台電": "3.11",
        "中油": "3.12"
    },
    "max_amount": 1000000,  # 100萬
    "data_dir": "/home/node/.openclaw/workspace/automation/tender/data",
    "log_dir": "/home/node/.openclaw/workspace/automation/tender/logs"
}

def setup_dirs():
    """建立必要目錄"""
    os.makedirs(CONFIG["data_dir"], exist_ok=True)
    os.makedirs(CONFIG["log_dir"], exist_ok=True)

def log(msg):
    """寫入日誌"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_file = os.path.join(CONFIG["log_dir"], f"{datetime.now().strftime('%Y-%m-%d')}.log")
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {msg}\n")
    print(f"[{timestamp}] {msg}")

def get_tenders(org_code, org_name):
    """取得標案列表"""
    url = "https://web.pcc.gov.tw/prg/prg2/bulletin.do"
    params = {
        "searchMode": "sc",
        "searchType": "bulletin",
        "pageSize": 50,
        "bulletinOrg": org_code,
        "bulletinTitle": "",
        "bulletinContent": ""
    }
    
    try:
        response = requests.get(url, params=params, timeout=30)
        response.encoding = 'utf-8'
        
        if response.status_code == 200:
            log(f"[{org_name}] 成功取得資料，長度: {len(response.text)}")
            return response.text
        else:
            log(f"[{org_name}] HTTP錯誤: {response.status_code}")
            return None
    except Exception as e:
        log(f"[{org_name}] 例外錯誤: {str(e)}")
        return None

def parse_tenders(html):
    """解析HTML取得標案資訊"""
    # 簡易解析 - 需要根據實際網頁結構調整
    tenders = []
    
    # 檢查是否有資料
    if "查無資料" in html or "無符合" in html:
        return tenders
    
    # 這裡需要根據實際HTML結構進行解析
    # 暫時返回測試資料
    
    return tenders

def check_tenders():
    """主檢查流程"""
    setup_dirs()
    log("========== 標案檢查開始 ==========")
    
    all_tenders = []
    
    for org_name, org_code in CONFIG["org_codes"].items():
        log(f"正在查詢: {org_name} ({org_code})")
        
        html = get_tenders(org_code, org_name)
        
        if html:
            tenders = parse_tenders(html)
            all_tenders.extend(tenders)
            log(f"[{org_name}] 找到 {len(tenders)} 筆標案")
        else:
            log(f"[{org_name}] 查詢失敗")
    
    # 儲存結果
    result = {
        "check_time": datetime.now().isoformat(),
        "tenders": all_tenders,
        "total": len(all_tenders)
    }
    
    result_file = os.path.join(CONFIG["data_dir"], "latest.json")
    with open(result_file, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    
    # 檢查是否有新標案
    last_check_file = os.path.join(CONFIG["data_dir"], "last_check.json")
    new_tenders = []
    
    if os.path.exists(last_check_file):
        with open(last_check_file, "r", encoding="utf-8") as f:
            last_data = json.load(f)
            last_tenders = set(last_data.get("tenders", []))
            new_tenders = [t for t in all_tenders if t.get("id") not in last_tenders]
    
    # 更新最後檢查
    with open(last_check_file, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    
    log(f"========== 檢查完成: 共 {len(all_tenders)} 筆 ==========")
    
    if new_tenders:
        log(f"新標案: {len(new_tenders)} 筆")
        return new_tenders
    
    return []

if __name__ == "__main__":
    check_tenders()

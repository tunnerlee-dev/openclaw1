#!/bin/bash
# 政府標案監控腳本 v1.1 - 加強版
# 監控：國防部、捷運局、台電、中油
# 金額：100萬以下
# 通知：LINE

# ==== 設定區 ====
DATA_DIR="/home/node/.openclaw/workspace/automation/tender/data"
LOG_DIR="/home/node/.openclaw/workspace/automation/tender/logs"
SCRIPT_DIR="/home/node/.openclaw/workspace/automation/tender"

# LINE Notify Token (請設定你的TOKEN)
LINE_TOKEN="${LINE_NOTIFY_TOKEN:-}"

# 標案來源
ORG_LIST=(
    "國防部|3AA100"
    "台北捷運|3.27"
    "高雄捷運|3.29"
    "台電|3.11"
    "中油|3.12"
)

# ========

mkdir -p "$DATA_DIR" "$LOG_DIR"

DATE=$(date +%Y-%m-%d)
TIME=$(date +%H:%M)
LOG_FILE="$LOG_DIR/${DATE}.log"

log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

send_line() {
    if [ -z "$LINE_TOKEN" ]; then
        log "LINE_TOKEN 未設定，跳過通知"
        return
    fi
    
    local message="$1"
    curl -s -X POST https://notify-api.line.me/api/notify \
        -H "Authorization: Bearer $LINE_TOKEN" \
        -H "Content-Type: application/x-www-form-urlencoded" \
        -d "message=$message" >> "$LOG_FILE" 2>&1
}

log "========== 標案檢查開始 =========="

# 擷取標案清單
extract_tenders() {
    local html_file=$1
    local org_name=$2
    
    # 使用 grep 簡易擷取標案標題
    # 實際需要根據網頁結構調整
    grep -oP '(?<=bulletinTitle=)[^&]+' "$html_file" 2>/dev/null | head -10
}

# 主檢查流程
check_org() {
    local org_name=$1
    local org_code=$2
    
    log "查詢: $org_name ($org_code)"
    
    URL="https://web.pcc.gov.tw/prg/prg2/bulletin.do?searchMode=sc&searchType=bulletin&pageSize=30&bulletinOrg=$org_code"
    
    RESPONSE=$(curl -s -L --max-time 30 "$URL" 2>&1)
    
    if [ $? -eq 0 ]; then
        local length=${#RESPONSE}
        local html_file="$DATA_DIR/raw_${org_code}_${DATE}_${TIME}.html"
        
        echo "$RESPONSE" > "$html_file"
        
        # 擷取標案標題
        tenders=$(echo "$RESPONSE" | grep -oP 'bulletinTitle=[^&"]+' | sed 's/bulletintitle=//' | head -5)
        
        if [ -n "$tenders" ]; then
            log "  -> 找到潛在標案"
            echo "$tenders" >> "$DATA_DIR/tenders_${org_code}.txt"
        else
            log "  -> 無新標案或需進一步解析"
        fi
    else
        log "  -> 連線失敗"
    fi
}

# 檢查每個單位
for ORG in "${ORG_LIST[@]}"; do
    org_name="${ORG%%|*}"
    org_code="${ORG##*|}"
    check_org "$org_name" "$org_code"
done

# 記錄檢查時間
echo "{\"last_check\": \"$(date -Iseconds)\", \"date\": \"$DATE\", \"time\": \"$TIME\"}" > "$DATA_DIR/last_check.json"

# 統計
total_tenders=$(cat "$DATA_DIR"/tenders_*.txt 2>/dev/null | wc -l)
log "========== 檢查完成: 共 $total_tenders 筆潛在標案 =========="

# 發送 LINE 通知
if [ -n "$LINE_TOKEN" ] && [ "$total_tenders" -gt 0 ]; then
    MSG="
🚨 政府標案監控提醒

日期：$DATE $TIME

已檢查單位：
- 國防部
- 台北捷運/高雄捷運
- 台電
- 中油

請登入系統查看詳細：
https://web.pcc.gov.tw

共 $total_tenders 筆潛在標案
"
    send_line "$MSG"
fi

log "檢查完成"

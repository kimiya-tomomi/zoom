# Zoom会議作成プログラム
# このプログラムはZoom APIを使って新しい会議を作成します

import requests
import base64

# ============================================
# Zoomの認証情報（あなたの情報に置き換えてください）
# ============================================
ZOOM_ACCOUNT_ID = "hk0LBdzLTI6VYuhNS1PwFg"
ZOOM_CLIENT_ID = "8r_kvHdTIu_QNVa9SAs4g"
ZOOM_CLIENT_SECRET = "SHIlcDgtsyUiZ5sIjVhVL8fYETc7tzk3"


def get_access_token():
    """
    アクセストークンを取得する関数
    Zoomにログインするための「合言葉」をもらいます。
    """
    credentials = f"{ZOOM_CLIENT_ID}:{ZOOM_CLIENT_SECRET}"
    encoded_credentials = base64.b64encode(credentials.encode()).decode()
    
    url = "https://zoom.us/oauth/token"
    
    headers = {
        "Authorization": f"Basic {encoded_credentials}",
        "Content-Type": "application/x-www-form-urlencoded"
    }
    
    data = {
        "grant_type": "account_credentials",
        "account_id": ZOOM_ACCOUNT_ID
    }
    
    response = requests.post(url, headers=headers, data=data)
    
    if response.status_code == 200:
        token = response.json()["access_token"]
        print("[OK] ログイン成功！アクセストークンを取得しました")
        return token
    else:
        print(f"[NG] ログイン失敗: {response.text}")
        return None


def create_meeting(access_token):
    """
    新しいZoom会議を作成する関数
    """
    url = "https://api.zoom.us/v2/users/me/meetings"
    
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }
    
    meeting_data = {
        "topic": "新しいZoom会議",
        "type": 2,
        "duration": 60,
        "timezone": "Asia/Tokyo",
        "settings": {
            "host_video": True,
            "participant_video": True,
            "join_before_host": False,
            "mute_upon_entry": True,
            "waiting_room": True,
            "auto_recording": "none"
        }
    }
    
    response = requests.post(url, headers=headers, json=meeting_data)
    
    if response.status_code == 201:
        meeting = response.json()
        print("[OK] 会議の作成成功！")
        return meeting
    else:
        print(f"[NG] 会議の作成失敗: {response.text}")
        return None


def main():
    print("=" * 50)
    print("Zoom会議作成プログラム")
    print("=" * 50)
    print()
    
    print("ステップ1: Zoomにログイン中...")
    access_token = get_access_token()
    
    if not access_token:
        print("プログラムを終了します")
        return
    
    print()
    print("ステップ2: 会議を作成中...")
    meeting = create_meeting(access_token)
    
    if not meeting:
        print("プログラムを終了します")
        return
    
    print()
    print("=" * 50)
    print("会議が作成されました！")
    print("=" * 50)
    print()
    print(f"会議名:        {meeting.get('topic', 'なし')}")
    print(f"会議ID:        {meeting.get('id', 'なし')}")
    print(f"パスワード:     {meeting.get('password', 'なし')}")
    print(f"参加リンク:     {meeting.get('join_url', 'なし')}")
    print(f"ホスト用リンク: {meeting.get('start_url', 'なし')}")
    print()
    print("=" * 50)


if __name__ == "__main__":
    main()

import requests
from pydub import AudioSegment
# from pydub.playback import play # playのインポートをコメントアウト
from IPython.display import Audio # IPython.displayからAudioをインポート

### とりあえず Colab から貼り付けて最低限削ったやつ

API_KEY = '(API_Key)' # !!!! 自分のAPIキー直接貼り付ける !!!!
LOCATION = 'Hiroshima,JP'
URL = f'http://api.openweathermap.org/data/2.5/forecast?q={LOCATION}&appid={API_KEY}&units=metric'

response = requests.get(URL)
weather_data = response.json()

# 天気データ（24時間分）の抽出
hourly_forecast = []
# weather_dataに'list'キーが存在するか確認
if 'list' in weather_data:
    for hourly in weather_data['list'][:8]:  # 3時間ごとのデータを24時間分（8セット）取得
        weather = hourly['weather'][0]['main']
        hourly_forecast.append(weather)
else:
    print("天気データを取得できませんでした。APIキーを確認してください。")
    hourly_forecast = [] # エラー時は空のリストにする

# 音楽フレーズのパスを定義
# 既存のMP3ファイル名に合わせて修正
sound_files = {
    'Clear': 'sunny_tune.mp3',  # 例: 晴れ
    'Rain': 'rainy_tune.mp3',   # 例: 雨
    'Clouds': 'cloudy_tune.mp3'  # 例: 曇り
    # 他の天気にも対応するファイルを追加できます
}

# デフォルトの音源ファイル（存在しない天候の場合など）
default_sound_file = 'domisodo.mp3' #ゆっくりドミソド

# 24時間ぶんくっつける
combined = AudioSegment.empty()
for weather in hourly_forecast:
    sound_file = sound_files.get(weather, 'default_tune.mp3')
    sound = AudioSegment.from_file(sound_file)
    combined += sound

combined.export('24hour_weather_tune.mp3', format='mp3')

# 生成されたMP3ファイルを指定
audio_file_path = '24hour_weather_tune.mp3'

try:
    # IPython.display.Audioで再生
    audio_player = Audio(audio_file_path)
    display(audio_player)
except FileNotFoundError:
    print(f"エラー: 音声ファイル '{audio_file_path}' が見つかりません。")
except Exception as e:
    print(f"音声ファイルの処理中にエラーが発生しました: {e}")

import re
import argparse
import os

def process_sql_file(file_path):
    if not os.path.exists(file_path):
        print(f"Error: {file_path} が見つかりません。")
        return

    # 1. ファイルを読み込む
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 2. SELECT 〜 FROM までを抽出
    # (?i)で大文字小文字無視、re.DOTALLで改行込み
    query_match = re.search(r'(?i)SELECT(.*?)FROM', content, re.DOTALL)
    
    # 3. テーブル名(FROMの直後の単語)を抽出
    # FROM の後の空白を除去して最初の単語を取得
    table_match = re.search(r'(?i)FROM\s+([a-zA-Z0-9_]+)', content)

    if query_match and table_match:
        extracted_query = query_match.group(0).strip()
        table_name = table_match.group(1)

        # 4. 出力ファイルパスの作成
        # 入力ファイルと同じディレクトリを取得
        dir_name = os.path.dirname(file_path)
        output_file_name = f"test_{table_name}.sql"
        output_path = os.path.join(dir_name, output_file_name)

        # 5. ファイルに書き出し
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(extracted_query)
        
        print(f"成功: クエリを抽出しました。")
        print(f"テーブル名: {table_name}")
        print(f"保存先: {output_path}")
    else:
        print("エラー: SELECT文またはテーブル名が見つかりませんでした。")

# CLI設定
parser = argparse.ArgumentParser()
parser.add_argument("-f", "--file", help="読み込むSQLファイルのパス")
args = parser.parse_args()

if args.file:
    process_sql_file(args.file)
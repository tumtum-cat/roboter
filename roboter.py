import csv
import os

filename = 'answers.csv'

def ask_name():
    return input('こんにちは！私はRobokoです。あなたの名前は何ですか？')
def ask_restaurant(name):
    return input (f'{name}さん。どのレストランが好きですか？')

def load_counts():
    counts = {}
    if not os.path.exists(filename) or os.path.getsize(filename) == 0:
        return counts
    with open(filename, 'r', newline='', encoding = 'utf-8-sig') as f:
     # ファイルを読み取りモードrで開く。
     #　newline=''→空行や改行が自動で行われないようにする

        first = f.readline()
        #1行目を読んでfirstに保存
        f.seek(0)
        if 'Name' in first and 'Count' in first:
            reader = csv.DictReader(f)
            #csvの1行を辞書として読み込む
            for row in reader:
                if not row: continue
                #rowが空ならその行の処理をスキップ
                restaurant = row.get('Name')
                #辞書からNameというキーを取得
                if restaurant:
                    counts[restaurant] = int(row.get('Count', 0) or 0 )
                #row.get('Count',0)→Countがあればその値を取り出し、なければ0を取り出す。
                #or 0 →定義されていなかったら0で返す。
        else:
            reader = csv.reader(f)
            for row in reader:
                if len(row) != 2: continue
                restaurant, count = row
                counts[restaurant] = int(count)
#if len(row) != 2: continueが実行されるとその行のデータは辞書に記録されない
#restaurant, count = row →アンパック　row = ['sushiro', '5']

    return counts

def save_counts(counts):
    with open(filename, 'w', newline='', encoding='utf-8-sig') as f:
#'w'書き込みモード。ファイルが存在すれば上書き。なければ新規作成。
        fieldnames = ['Name', 'Count']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
#先頭のヘッダー行に'Name', 'Count'を書き込む
#fieldnames=fieldnames→左辺は引数、右辺は変数。
#左辺のfieldnamesは、DictWriter に「列名のリスト」を渡すために必要な名前
        for restaurant, count in counts.items():
            writer.writerow({'Name': restaurant, 'Count': count})
#counts.items() は辞書の (キー, 値) の組を挿入順に取り出す。
#writerow()一行ずつ辞書をCSVに追加

def get_popular_restaurants(counts, n=2):
    if not counts:
        return []
    return sorted(counts, key=counts.get, reverse=True)[:n]
#複数データがないときは空リストを返すのが自然
#sorted(counts) 辞書のキー（店名）を並べ替える
#key = counts.get そのキーに対応する値を基準にする
#reverse = True 降順
#[:n] n件だけスライス

def main():
    counts = load_counts()
    name = ask_name()
    populars = get_popular_restaurants(counts, 2)

    chosen_restaurant = None
#初期化（まだ値が決まっていない）変数未定義エラーを防ぐ

    if populars:
        print(f'私のオススメのレストランは、{populars[0]}です。')
        answer = input('このレストランは好きですか？(Yes/No):')
        if answer.lower().startswith('y'):
            chosen_restaurant = ask_restaurant(name)
            counts[chosen_restaurant] = counts.get(chosen_restaurant, 0) + 1
            save_counts(counts)
            print(f'{name}さん。ありがとうございました。\n良い一日を！さようなら。')
            return
        #counts.get(chosen_restaurant, 0)はdict.get(key, default)の意味
        #count[...]は辞書の特定キーの値を更新するという意味。もしキーがなければ新規追加

        elif len(populars) > 1:
            #リストの要素数を数える関数。len(['Sushiro', 'Kura Sushi'])  # → 2
            print(f'私のオススメのレストランは、{populars[1]}です。')
            answer2 = input('このレストランは好きですか？(Yes/No):')
            if answer2.lower().startswith('y'):
                chosen_restaurant = ask_restaurant(name)
                counts[chosen_restaurant] = counts.get(chosen_restaurant, 0) + 1
                save_counts(counts)
                print(f'{name}さん。ありがとうございました。\n良い一日を！さようなら。')
                return

#最終的に好きなレストランを質問
    chosen_restaurant = ask_restaurant(name)
    counts[chosen_restaurant] = counts.get(chosen_restaurant, 0) + 1
    save_counts(counts)
#dict.get(key, default)+1 keyが辞書に存在すればその値+1を返す。無ければdefault+1を返す
#[chosen_restaurant]はリストではなくキー。レストランが存在すればその値を+1する。

    print(f'{name}さん。ありがとうございました。\n良い一日を！さようなら。')

if __name__ == '__main__':
    main()

#pythonには__name__という特別な変数が与えられている。
#ファイルを直接実行するときだけ、__name__の値が__main__になる。
#（直接実行されたときだけmain()を呼び出す。）
#逆に他のファイルからインポートされた時はそのファイル名になる。

#test

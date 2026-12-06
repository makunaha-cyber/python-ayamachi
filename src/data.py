# Python 過ちあるある の誤り集
# 1つの誤りは ( 誤り, 正しい書き方, コメント ) の3つ組。増やすときは同じ形の行を足す（行の最後のカンマを忘れずに）

MISTAKES = [
    # ---- 列の取り出し ----
    ("df['Age','Embarked']", "df[['Age','Embarked']]",
     "何列も取り出すときは、名前のリスト[ ]をさらに[ ]で囲む。一重だと全体を1つの列の名前として探して KeyError"),
    ("y = train[['Survived']]", "y = train['Survived']",
     "答え(y)は1本の列(Series)。二重かっこだと1列だけの表(DataFrame)になり、形が(891, 1)になる"),
    ("y.columns", "y.name",
     "Series(1本の列)には columns がない(AttributeError)。列の名前は name で見る"),
    ("test['PassengerID']", "test['PassengerId']",
     "列の名前は大文字・小文字を区別する。最後の d は小文字"),

    # ---- () の付け忘れ・付けすぎ ----
    ("df.shape()", "df.shape", "shape は命令ではなく値。() は付けない"),
    ("train.head", "train.head()",
     "() がないと命令そのものが表示される(<bound method ...>)"),
    ("train['Fare'].median", "train['Fare'].median()",
     "() がないと中央値を計算せず、命令そのものを渡してしまう。エラーにならないので気づきにくい"),
    ("sc = StandardScaler", "sc = StandardScaler()",
     "道具を使うときは () を付けて呼び出す。忘れると missing 1 required positional argument のエラー"),
    ("shunyu.on_change = keisan()", "shunyu.on_change = keisan",
     "「あとで呼んでね」と登録するときは関数そのものを渡す。() を付けるとその場で呼んでしまう"),

    # ---- import ----
    ("import pandas", "import pandas as pd",
     "as pd を付けないと、pd.read_csv の pd が見つからない"),
    ("from sklearn.model_selection train_test_split",
     "from sklearn.model_selection import train_test_split",
     "「どの引き出しから(from)」「何を取り出すか(import)」。import を書き忘れると SyntaxError"),
    ("import sklearn.model_selection cross_val_score",
     "from sklearn.model_selection import cross_val_score",
     "1つの道具だけ取り出すときは from ... import ... の形"),
    ("DecisionTreeClassifer", "DecisionTreeClassifier",
     "Class + ifier。i が1つ足りないと NameError: ... is not defined"),
    ("TreeDecisionForest()", "DecisionTreeClassifier()",
     "決定木(DecisionTree)とランダムフォレスト(RandomForest)が混ざった、存在しない名前"),

    # ---- 学習と採点 ----
    ("X_train, y_train, X_test, y_test = train_test_split(X, y)",
     "X_train, X_test, y_train, y_test = train_test_split(X, y)",
     "名前は自由でも順番は決まっている（X訓練、Xテスト、y訓練、yテスト）。入れ替えると fit で ValueError"),
    ("model.fit(X_train)", "model.fit(X_train, y_train)",
     "学習には問題(X)と答え(y)の両方が必要"),
    ("model.score(X_train)", "model.score(X_test, y_test)",
     "採点にも答えが必要。学習に使っていないデータで測らないと、練習問題の点数になる"),
    ("model.cross_val_score(X, y, cv=5)", "cross_val_score(model, X, y, cv=5)",
     "cross_val_score はモデルの部品ではなく、モデルを採点する道具。モデルはかっこの最初に渡す"),
    ("cross_val_score(model, X, y, sv=5)", "cross_val_score(model, X, y, cv=5)",
     "cv は cross validation(交差検証)の頭文字"),
    ("cross_val_score(model, X_train, y_train, cv=5)", "cross_val_score(model, X, y, cv=5)",
     "分ける作業は関数がやる。分ける前の全員(X と y)を渡す"),
    ("y_pred = model.predict(X_test)  # 提出用", "y_pred = model.predict(test[col])",
     "X_test は train から分けた検証用。提出するのは test.csv の予測"),
    ("df.mode()[1]  # 2番目に多い値", "df.value_counts()",
     "mode() は一番多い値の一覧。[1] は同点のときの2つ目。2番目に多い値は value_counts() で見る"),

    # ---- map ----
    ("train['Sex'].map{'female':0,'male':1}", "train['Sex'].map({'female':0,'male':1})",
     "map は命令なので丸かっこ( )が必要。その中に辞書{ }を入れる"),
    ("map({'female':'0','male':'1'})", "map({'female':0,'male':1})",
     "' ' で囲むと数字ではなく文字の「0」になる"),
    ("map のセルを2回実行", "map のセルは1回だけ・確認は別のセルで",
     "1回目で male が 1 に変わるので、2回目は対応表に合う値がなく全部 NaN になる"),

    # ---- 提出ファイル ----
    ("{'PassengerId':'test['PassengerId']', 'Survived':'y_pred'}",
     "{'PassengerId':test['PassengerId'], 'Survived':y_pred}",
     "辞書のキー(列の名前)は文字なので ' ' で囲むが、値は変数そのものなので囲まない"),
    ("{'PassengerId':test['PassengerId'], 'pred':y_pred}",
     "{'PassengerId':test['PassengerId'], 'Survived':y_pred}",
     "Kaggle の提出ファイルの列の名前は PassengerId と Survived と決まっている"),
    ("submission.to_scv(...)", "submission.to_csv(...)", "CSV(Comma-Separated Values)の順で csv"),
    ("to_csv(submission.csv, index=False)", "to_csv('submission.csv', index=False)",
     "ファイル名は文字なので ' ' で囲む。ないと submission の csv という部品を探してエラー"),
    ("submission.to_csv('submission.csv')", "submission.to_csv('submission.csv', index=False)",
     "index=False がないと、先頭に行番号の列が増える"),
    ("pd.to_csv('out.csv')", "df.to_csv('out.csv')",
     "to_csv は表(DataFrame)が持っている命令。保存したい表のうしろに付ける"),

    # ---- かっこ・文字 ----
    ("print(model.score(X_test, y_test)", "print(model.score(X_test, y_test))",
     "開いたかっこの数と、閉じたかっこの数をそろえる"),
    ("train['Embarked] = ...", "train['Embarked'] = ...",
     "' の閉じ忘れ。文字の色がずっと赤いままになるのが目印"),
    ("page.update()　# 全角スペース", "page.update()  # 半角スペース",
     "# より前の全角スペースは SyntaxError: invalid non-printable character U+3000"),

    # ---- pandas・日付 ----
    ("rename(columns={'count','count_1'})", "rename(columns={'count':'count_1'})",
     "カンマだとセット(set)になる。「古い名前:新しい名前」はコロンでつなぐ辞書"),
    ("relativedelta(months-1)", "relativedelta(months=1)",
     "months-1 だと months という変数を探して NameError。名前を付けて渡すときは ="),
    ("df['date'].dt.strftime('%Y%m')  # 中身が文字", "pd.to_datetime(df['date']).dt.strftime('%Y%m')",
     "dt が使えるのは日付の型だけ。先に pd.to_datetime で日付に直す"),
    ("pd.merge(a, b, on='年月')  # int64 と str", "a['年月'] = a['年月'].astype(str)",
     "merge のキーは型をそろえる。見た目が同じでも int64 と str はつながらない"),
    ("('C:/data/train.csv').exists()", "Path('C:/data/train.csv').exists()",
     "Path を付けないとただの文字。'str' object has no attribute 'exists'"),
    ("arr.head()  # fit_transform の結果", "arr[:5]",
     "fit_transform は numpy の配列を返すので head() がない。pd.DataFrame に直すか [:5] で見る"),

    # ---- 制御 ----
    ("if not push(North):\n    break\n    move(North)", "if not push(North):\n    break\nmove(North)",
     "break のうしろの行は二度と実行されない。if と同じ高さに下げる"),
    ("if get_pos_y() != 31:\n    move(North)", "while get_pos_y() != n - 1:\n    move(North)",
     "if は1回しか判定しない。「着くまで何回でも」なら while"),
]

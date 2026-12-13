# 給 AI 助理

- 使用者用注音輸入法，有時忘記切換，訊息會變成按鍵本身的「火星文」，例如 `su3cl3`（ㄋㄧˇ ㄏㄠˇ，你好）、`ji394su3`（ㄨㄛˇ ㄞˋ ㄋㄧˇ，我愛你）、`hk4g4`（ㄘㄜˋ ㄕˋ，測試）。看到英文字母夾著 `3`、`4`、`6`、`7` 或 `,`、`.`、`/`、`;` 的怪字串時，不要當成亂碼或英文縮寫：先依下面的大千式鍵位轉回注音（`3`、`4`、`6`、`7` 與空白是聲調，也是字與字的分界），再大致轉成漢語拼音，用讀音猜意思。猜不準時，在 chat 中說出猜測並向使用者確認。

  ```text
  1ㄅ 2ㄉ 3ˇ 4ˋ 5ㄓ 6ˊ 7˙ 8ㄚ 9ㄞ 0ㄢ -ㄦ
  qㄆ wㄊ eㄍ rㄐ tㄔ yㄗ uㄧ iㄛ oㄟ pㄣ
  aㄇ sㄋ dㄎ fㄑ gㄕ hㄘ jㄨ kㄜ lㄠ ;ㄤ
  zㄈ xㄌ cㄏ vㄒ bㄖ nㄙ mㄩ ,ㄝ .ㄡ /ㄥ
  ```

- `.DS_Store`（macOS Finder 在每個資料夾產生的檔案）不進 git：`.gitignore` 要有 `.DS_Store` 一行（任何層級的資料夾都適用），`git add` 時也不要加進去。發現它已經被 commit 過時，只用 `git rm --cached` 不夠，還要從整個歷史中刪除，例如 `git filter-repo --invert-paths --path-glob '*.DS_Store'`。改寫歷史之後要 force push，push 之前先在 chat 中向使用者確認。

# 日期與檔名

- 講義、考卷的檔名與資料夾以日期 `MMDD` 開頭。這門課星期一上課（0907、0914、0921、1005、1012；0929 是星期二），正式期中考在期中考週前一週的星期一上課時間。考卷檔名的後綴是 `midmock`（模擬考）與 `midtrue`（正式考），期末考是 `finalmock` 與 `finaltrue`：期末模擬考 `1213/1213finalmock.tex`（星期日，使用者指定的），正式期末考 `1214/1214finaltrue.tex`（星期一上課時間）。
- 星期幾以 7 天為週期：兩個日期相差 7 的倍數才是同一個星期幾。從既有檔名推算新日期時，先確認原本那天是星期幾（例如 `date -d 2026-10-13 +%a`），不要直接加 7。例如 1013midmock 是星期二，1013 + 7 = 1020 也是星期二，但正式期中考在星期一，所以是 1019midtrue。
- 使用者指定的日期如果和上課日的星期幾不符，先在 chat 中提醒使用者那天是星期幾、上課日是哪天，再依使用者的決定命名。

# 考卷

- 考卷用 LaTeX（xelatex）出，題目卷之後接答案卷：`\problem{n}` 在答案卷上留 $n$ em 的空白，`\Problem{...}` 把方格（`\grid`）或空白圖放到答案卷上。編譯時加 `-synctex=1`（`xelatex -synctex=1 ...`）。
- 正式考卷在考完之前，整個資料夾加進 `.gitignore`（現在是 `1214/`），PDF 也不進 git；考完再從 `.gitignore` 拿掉、commit。
- 題庫放在 `\end{document}` 之後，依講義日期分類。期末考的題庫只放在 `1214/1214finaltrue.tex`，模擬考與正式考共用，所以考完之前不會公開。
- 學號雜湊：學號去掉字母乘以 $213214321$ 再模 $10^9$ 得到九位數 $N$，再取每一位模 $2$、$3$、$4$、$5$ 得到 $a_i$、$b_i$、$c_i$、$d_i$（$i = 1, \dots, 9$）。1019midtrue 乘的是 $67$、模 $10^8$，同一系同一年的學生 $N$ 的前三位幾乎相同，所以期末考改掉。是非題前用 `\nextten` 把題號進位到 $10$ 的倍數，說明裡寫 `第 $\tfbase + i$ 題`。
- 每個 `\problem`、`\Problem` 那一行的行尾註解寫題號與出處，例如 `\problem{10} % 87 % 1130`。增刪題目後跑 `python3 number_problems.py <考卷>.tex` 重新編號（`--check` 只檢查），它照 TeX 的算法數題號，`\end{document}` 之後的題庫不編號。`%` 前面要留一個空格，否則 `%` 吃掉換行，題幹會貼著題號的圓圈。
- 對答案的網頁（`1019/1019midanswer.html`）是考完之後依答案卷上每題的位置做的；期末考比照做成 `1214/1214finalanswer.html`。

# Notebook 格式

- 講義直接呈現整理後的知識，而不需要糾正 prompt 因為 prompt 寫太快本來就很容易錯。任何需要釐清 prompter 的用詞或觀念時，在 chat 中說明，不寫進講義。例如直接介紹螢光讀取，不加上「不宜直接稱為『化學放光』」之類的話。
- 中文排版請依照 [中文文案排版指北（GitHub README）](https://github.com/sparanoid/chinese-copywriting-guidelines/blob/master/README.md)。
- 中文的並列項目，要用頓號就全部用頓號（`BEC、BSC、AWGN`），要用連接詞就全部用連接詞（`BEC 或 BSC 或 AWGN`），不要混用。用逗號或分號隔開的並列項目也一樣，不要只在最後一項之前加連接詞（如 `，以及`、`；或`）。英文列舉「前面用逗號、最後一項前加 and 或 or」的文法不適用於中文，不論有沒有 Oxford comma 都不要套用：不寫 `BEC、BSC 或 AWGN`，也不寫 `BEC、BSC、或 AWGN`。
- 矩陣方向一律使用英文 `row` 與 `column`，不使用中文對應詞，以避免地域用法歧義。
- 數學符號與公式在中英文混排時也視為英文，適用相同的空格與標點規則：與中文字之間加空格，與全形標點之間不加空格。例如 `當 $p$ 很小時`、`若 $d = 4$，則能更正 1 個錯誤`、`距離（$d$）`。
- 講義中的英文散文請依照 AMS Style Guide（AMSSG）的規範書寫，不只限於引號規則。例如採用邏輯引號（logical quotation）：句尾標點（句號、逗號等）若不屬於被引用的文字本身，應放在右引號之外，如 `the term "bounded"` 而非 `"bounded."`；只有標點本身就是引文的一部分時才放在引號內。
- 建立或修改 `.ipynb` 講義時，每個 section title（包含各級 Markdown 標題 `#` 至 `######`）必須獨立放在一個 Markdown cell；內文、公式、表格、圖片、其他標題應放在其他 cells。
- 每個 cell 的內容不得有 leading empty line 或 trailing empty line；分段所需的空白行只保留在 cell 內容中間。編輯後跑 `python3 strip_blank_lines.py` 清掉（參數與 `fix_languageid.py` 相同，`--check` 只檢查）；VS Code 拆 cell 時常留下這種空行。
- Markdown cell 大概五行，這是為了 jk 翻 cell 的時候不要一次捲動太多。依講述的步驟切 cell：展示公式和引出它的句子放在同一格，之後的說明常另起一格；主張、例子與結論各自一格。行數以呈現的高度計：`python3 line_widths.py --cells` 估計每個 Markdown cell 呈現後有幾行高（展示公式每列算一行，含分數、積分、求和等的列算兩行，每個展示公式再加一行上下留白），列出超過 7 行的；這是候選清單，一句話包住展示公式而拆不開的 cell 可以超過。Code cell 依功能與語意切分（例如一組資料、一個函式與它的用法、一張圖、一組檢查各一格），不要把一個函式或一個迴圈拆到兩格；在尊重功能的情況下同樣接近五行：函式太長時先抽出輔助函式或改寫得更精簡，模擬與畫圖分開成兩格。
- 講義用到的照片與圖檔（板書照片、截圖等）放在以講義日期命名的資料夾（例如 `1012/`），檔名用簡短的英文名稱（小寫、以 `-` 連接），描述圖中畫了什麼，或補充、說明了什麼，例如 `0923/ball-leaves-hilltop-anytime.png`、`0930/two-paths-around-small-rectangle.png`。不要用 `image-1.png`、`IMG_1924.jpeg` 這類流水號，也不要加 `-board`、`-annotated` 這類只說明圖片形式的字尾。檔名會出現在講義原始碼、`git log`、`ls` 中，alt text 只有渲染後才看得到。改名時一併更新講義中的連結。照片保留拍攝時的完整解析度與畫質，不要另存縮小的複本。唯一的例外是 1130：SC decoding 一步一步拍了 30 張，連同其他照片共 41 張 151MB，所以在維持原解析度的情況下降低 JPEG 品質，壓到每張約 1MB；之後不要比照辦理，除非使用者再次要求。格式要能在 VS Code 與 GitHub 上直接顯示（JPEG、PNG、WebP）；iPhone 的 HEIC 先轉成同解析度的 JPEG 再放進資料夾。同一張照片在 repo 中只留一份。
- Markdown 內文按句子分行，讓每個句子在呈現時也另起一行；同一段落內使用行尾兩個空格加換行，不只在原始碼中換行。長句可依語意在子句之間分行，參照使用者既有排版。空行只用於真正換段，公式前後仍遵循下述 TeX 段落規則。
- Sage 程式碼的 cell 語言標記使用 `python`，以顯示語法配色；每個 code cell 的 `metadata.vscode.languageId` 與 notebook 的 `metadata.language_info.name` 都設為 `python`，不可設為 `sage`。執行核心仍使用 SageMath，保留 `metadata.kernelspec` 的 SageMath 設定。儲存後檢查所有 code cells，避免編輯器留下 `languageId: sage`。
  - **不要再把語法配色改成 sage。** 缺少 `metadata.vscode.languageId` 同樣算違規：VS Code 會退回 kernelspec 的 `"language": "sage"`，結果語法配色消失。因此每個 code cell（包含新增的 cell）都必須明確寫上 `"metadata": {"vscode": {"languageId": "python"}}`。
  - 不要修改 `metadata.kernelspec`（保留 `"language": "sage"`、`"name": "sagemath"`），也不要把 `language_info.name` 改成 `sage`。
  - 每次編輯 `.ipynb` 後都要跑 `python3 fix_languageid.py`（不加參數時處理資料夾內所有講義，也可以只指定檔名），它會把缺漏或為 `sage` 的 `languageId` 補成 `python`；只檢查、不修改時加 `--check`。VS Code 存檔時會拿掉 `languageId`，所以使用者在 VS Code 編輯過的講義，commit 前也要再跑一次。三門課用同一份 `fix_languageid.py`、`strip_blank_lines.py`、`display_widths.py`、`line_widths.py`，修改時三份一起改。
  - Sage 的 preparser 會把 `^` 換成次方 `**`（`^=` 也是），所以 code cell 裡不要用 `^` 表示 XOR，改寫成 `(a + b) % 2`；也不要用 Sage 專用的 `^^`，因為 cell 標記成 `python`。1130 的 polar encoder 曾因此全部算錯，而用一般 Python 或 numpy 測試時看不出來。
  - 新寫或修改的 code cells 要在 SageMath kernel 中跑一次，確認沒有 error，並打開畫出的圖確認圖例、座標軸標籤沒有遮住或被切掉，例如 `sage -python -m nbconvert --to notebook --execute --ExecutePreprocessor.kernel_name=SageMath-10.10 --allow-errors --output <暫存檔> <講義>`（kernel 名稱用 `jupyter kernelspec list` 查）。這只是檢查程式能不能用：使用者會自己 run all，所以輸出寫到暫存檔，不要覆蓋講義，也不必把執行結果存進講義。
- LaTeX 原始碼要加上適當空格，讓公式容易閱讀：二元運算子與關係符號（如 `+`、`-`、`=`、`\in`、`\le`）兩側留空格，逗號後留空格。例如 `s_b(t) = A\cos(2\pi f_ct + \pi b),\qquad b \in \{0, 1\}`。上下標內例外，見下一條。
- 上標與下標（`_{...}`、`^{...}`）內的原始碼不加空格：TeX 排版上下標時本來就省略運算子、關係符號、逗號周圍的間距，原始碼也比照呈現效果。例如寫 `a_{n+1}`、`(z - a)^{n+1}`、`\sum_{n=0}^\infty`、`\oint_{|z-a|=r}`、`\sum_{n\ge1}`、`\lim_{z\to a}`，不寫 `a_{n + 1}`、`\sum_{n = 0}`、`\oint_{|z - a| = r}`、`\sum_{n \ge 1}`。`\ge`、`\to` 等控制序列前面不加空格；後面只在接字母時保留一個空格，因為 TeX 需要它來結束控制序列名稱（如 `\to a`、`\ge N`）；接數字或其他符號時不加（如 `\ge1`、`\to0`、`\to\infty`）。`\text{...}` 內的文字照常空格。上下標內也不加 `\,` 等間距指令，例如寫 `q^{\max(u-d+1,0)}`。積分的微分符號前的 `\,` 不受這項規則限制，例如 `e^{-\int P\,dx}`。上下標裡並列兩組條件時，用 `\ ` 隔開比較好讀，例如 `_{1\le i\le n,\ 0\le j\le n-k-1}`。上下標以外的部分仍依上一條加空格。
- 行內公式與前後文字的間距依上述混排規則處理；`$` 與公式內容之間不加空格。
- 函數的冪次寫在引數之後，此時引數加括號：`\sin(\pi t)^3`、`\cos(\theta)^2`，不寫成 `\sin^3(\pi t)`、`\cos^2\theta`。指數是對函數值取冪，不是函數名的一部分。
- 除此之外，函數引數**只在會被誤讀時**才加括號，不要一律加。後面緊接另一個因式或上標時加：`\cos(a) I`、`\sin(\pi t)^3`、`\ln(3/2)`、`\sin(x)\cos(x)`。後面是關係符、運算子、逗號、`\frac` 之類的群組邊界或行尾時不加，因為那些本來就分隔得很清楚：`\ln2 \approx 6.93`、`\frac{\ln2}{0.005}`、`$\sin x$`、`\sin y = 0`、`\ln|y|`。
- 算子與其作用對象之間、以及帶有上下標的因式之間，在原始碼留一個空格：`T_a y`、`D y`、`D T_a y`、`P(D) y`、`e^{-ia} z`、`\frac{a^2 D^2}{2!}`。純量並列不加空格，例如 `cy`、`iy'`、`Ce^{rt}`。函數值與其後因式之間同樣留一個空格：`\cos(a) I + \sin(a) D`，不寫成 `\cos a\,I + \sin a\,D`。
- 展示公式 `$$ ... $$` 前後的空行依 TeX 的段落語意處理：空行代表換段，不是單純增加視覺留白。公式延續前文時，前文與公式之間不加空行；後文延續同一段時，公式與後文之間也不加空行。上下都有空行會讓公式獨立成段，通常不合講述脈絡，因此不要慣例性地在兩側都加空行；只在語意確實換段時留空行。
- 展示公式呈現時太長（例如一長串等號，或用 `\qquad` 並列好幾個式子），考慮改用 `$$\begin{aligned} ... \end{aligned}$$` 分成幾列。一串等號在某個 `=` 前斷開，各列以 `&=` 對齊；並列的式子（例如 $u_1'$ 與 $u_2'$）各佔一列，同樣以 `&=` 對齊；左邊太長、使右邊放不下時，不要在右邊中間斷：讓左邊自成一列，之後每列以 `=` 開頭，寫成 `&\text{左邊} \\ &\quad = \text{右邊}_1 \\ &\quad = \text{右邊}_2`（對齊點放在每列開頭，左邊才不會把右邊推寬）；有自然的短名字時，也可以補一個短的左邊（例如 `y &= ...`、`P(m) &= ...`）。只有右邊本身就太長時，才在它的 `+`、`-` 前斷開，續行以 `&\quad +` 開頭。用 `aligned` 放在 `$$` 內，不用 `align`，三門課都這樣寫。`python3 display_widths.py` 用 pdflatex 量出每個展示公式的寬度，列出超過 25em 的（`--max` 改上限，`--all` 列出全部）；這是候選清單，要不要拆、在哪裡拆仍依語意判斷。使用者說某個展示公式太長時，先用 `display_widths.py --all` 量它的寬度；如果比目前的上限（腳本裡的 `DEFAULT_MAX_EM`）窄，就把上限降到它的寬度以下（取整數），並在 `DEFAULT_MAX_EM` 上方的註解記下這次的寬度，三份腳本一起改。
- 不要連續放兩個以上的展示公式（兩個 `$$ ... $$` 之間沒有文字）：每個 `$$` 是獨立的展示公式，各有上下留白，列距比多列公式大，也無法對齊。並列的式子合併成一個 `aligned`，以共同的關係符號（`=`、`\Longrightarrow`、`\rightleftharpoons` 等）對齊，`(n = 1)`、`\text{second order}` 這類標註放在 `&&` 之後；沒有共同對齊點時改用 `gathered`（同樣放在 `$$` 內，不用 `gather`）。後一式是由前一式推得的步驟時不合併，改在兩式之間加連接詞（如 so、and、hence）。
- 呈現後的每一行不要太長：超過約 30em（10pt 字體；行內公式依 KaTeX 放大 1.21 倍計算，純文字約 65 個英文字元或 30 個中文字）就依下一條的斷點優先順序換行，30–33em 而沒有好斷點的行（例如一串並列的名詞）可以保留。`python3 line_widths.py` 用 pdflatex 量出每一行的寬度，列出超過 30em 的（`--max` 改上限，`--all` 列出全部）；這是候選清單，要不要斷、在哪裡斷仍依語意判斷。上限是依使用者在 Complex2026 `1106.ipynb` 手動斷行的結果校準的（2026-11-05）：34em 以上的行全部斷開，27em 以下的都保留。使用者說某一行太長時，先用 `line_widths.py --all` 量它的寬度；如果比目前的上限（腳本裡的 `DEFAULT_MAX_EM`）窄，就把上限降到它的寬度以下（取整數），並在 `DEFAULT_MAX_EM` 上方的註解記下這次的寬度，三份腳本一起改。
- 同一段落內要換行時（結尾加兩個空格的 Markdown 換行），依優先順序選擇斷點：句號後幾乎都要換行（`\allowbreak[4]` 的感覺）；分號後盡量換行（`\allowbreak[3]`），除非分號後的子句太短；冒號後與分號同級，也盡量換行，除非冒號後的內容太短，例如 `Superposition fails for nonhomogeneous equations:` 之後換行接 `if $L y_1 = g$ and ...`；非列舉用途的逗號（如 `Because A, so B` 這種連接子句而非列舉項目的逗號）也是很好的斷點，因為這類句子通常很長；行內公式 `$...$` 的開頭與結尾同樣是很好的斷點。這些標點只是提示；真正的判準是句子的語法結構（把句子看成 AST）：選最接近根的連接處斷。離根近的連接詞或介系詞（如 `with`、`and`、`so that`、`exactly when`、`which`）比深層子結構裡的逗號更好，例如 `we let $...$ with $...$ and $...$,` 在 `with` 前斷（`let` 更接近根，但在 `let` 前斷沒有意義）。主詞與述語之間是好斷點；句首的片語或子句（如 `For the same reason,`、`If $(b - a)^2 = 4ac$,`、`Over a short step $dx$,`）可以單獨成一行，但整句只需要斷一次時，選讓兩邊比較平衡的斷點。同一層的斷點之間（例如列舉裡的逗號與 `and` 都是同一層的二元連接），選在最長的那一項前面斷，讓長項自成一行、短項留在一起，就像在最長的加項前斷開一個和：`For A1–A5, write $y_1$, $y_2$, $W$,` 換行接 `and the right-hand side $f$ of the standard form only.`，斷在 `and` 前不是因為 `and` 比逗號高，而是因為最後一項最長。較長的行內公式喜歡放在行首：即使它是前面動詞、介系詞或名詞的對象，也可以在公式前斷，公式後面短短的尾巴跟著公式留在同一行，例如 `The chain rule gives` 換行接 `$\frac{dy}{dt} = \frac{dx}{dt}\frac{dy}{dx} = x\frac{dy}{dx}$, so`、`K1. Write the general solution of` 換行接 `$4x^2 y'' + y = 0$ on $(-\infty, 0)$ only.`、`The auxiliary equation` 換行接 `$m^2 - 5m + 6 = (m - 2)(m - 3) = 0$ gives`。`The chain rule gives` 這一例只在原始碼換行（`gives` 後不加兩個空格），呈現時仍是同一行。不要讓很短的開頭（如 `The chain rule`、`This explains`）單獨成一行。行內公式本身太長時，同樣在它最上層的關係符號（通常是 `=`）前拆成兩段行內公式再換行，第二段以該符號開頭，例如 `Then $u_1 y_1 + u_2 y_2 + u_3 y_3$` 換行接 `$= \ln(\sec x) + 1 - \sin(x) \ln(\sec x + \tan x)$.`。
- Markdown 原始碼的每一行以 70 個字元為目標、80 為上限（中文字一個算一個字元）。超過時依上一條的斷點順序斷開；新寫或修改的段落一開始就照這個長度斷好，改完用 `len` 檢查一次。只因為原始碼很長才需要斷、呈現時並不長的行，用一般換行（行尾不加兩個空格），呈現時仍接在同一行；但 Markdown 會把一般換行呈現成一個空格，所以這種斷只放在本來就該有空格的地方，例如中文字與行內公式或英文之間，不要放在兩個中文字之間或全形標點之後。展示公式的原始碼太長時，在 `=` 等關係符號前換行，不影響呈現。
- 對 LaTeX 空格的詳細用法有疑問時，參照既有 `.ipynb` 講義與使用者已調整的公式格式。但既有原始碼可能有使用者沒注意到的不一致，不能當作規範的依據，也不要從既有寫法反推出新慣例。新寫的內容依 AGENTS.md 的規則；發現既有寫法與規則衝突，或遇到規則沒涵蓋的情況時，在 chat 中向使用者提出（指出位置與兩種寫法），由使用者決定。
- 講義中引用本課較早的講義（內容、圖、作業）時，寫成 `Recall that in 1012 we proved ...` 這類句子，引用作業時寫成 `Recall from the 0914 homework that ...`，用講義的日期（檔名去掉 `.ipynb`，不做連結）指明是哪一份；不要只寫 from the previous lecture 或 from an earlier lecture。
- 同時存在三門課的講義 ~/Correct2026, ~/Complex2026, ~/Differ2026，請互相參考，尤其是互相參考對方的 AGENTS.md
  - 互相參考只限於格式與排版慣例。三門是不同的課，學生不一定同時修，所以每門課的講義都要自成一體：不要引用其他課的內容，也不要假設學生學過（例如 Differ2026 的 exact equation、closed form 或 winding number 作業）；需要的概念在本課講義中自行定義。本課較早的講義則可以沿用。
- 英文標題大小寫依層級統一：`# GOOD JOB`（全大寫）、`## Good Job`（Title Case）、`### Good job`（Sentence case，以下層級亦同）。Title Case 的冠詞、連接詞、介系詞通常小寫，標題開頭、結尾、冒號後開頭除外；Sentence case 保留專有名詞與縮寫的慣用大小寫。數學公式、程式碼、連結網址保持原樣。
- LaTeX 數字的千分位分隔符號使用 `{,}`，括號內不加空格，例如 `201{,}000`；一般列舉項目或參數之間的逗號仍依原規則在逗號後留空格。
- 新建 `.ipynb` 講義時，在講義末尾預留兩個作業 section，依序為 `## 週五作業` 與 `### 週一作業`，之後再補上實際題目內容。
- 畫圖時，連續的量（例如 $p$、$\epsilon$、$\sigma$）當橫軸；整數的參數（例如迭代次數 $\ell$、長度 $n$）不要當橫軸，改成每個值畫一條曲線，用 legend 標示。例如 1123 的 population dynamics 畫 $B(\mathsf a_\ell)$ 對 $p$，每個 $\ell$ 一條曲線。例外是畫隨機過程的軌跡：每條曲線是一次模擬（sample path）時，曲線已經用來區分樣本，迭代次數就放在橫軸，例如 1109 的十次模擬與期望值。
- 作業要學生畫圖時，照往例附上答案的圖，寫成「……應該長得像下圖，但請自己用程式畫一張」，例如 1109 的 Elias 階梯圖、1123 的 AWGN mixing density。圖沒辦法抄，所以直接給。圖檔用 SageMath 畫，依上面的圖檔規則放在講義日期的資料夾。
- 定義 LaTeX 巨集時使用 `\def`，不使用 `\newcommand` 或 `\renewcommand`，例如 `\def\FF{\mathbb F}`。

# 待辦（2026-11-23 記下，處理完就刪掉該項）

- 1130：請使用者核對 5G NR 的細節（上行最長 $N = 1{,}024$、下行最長 $512$、所有長度共用一條長度 $1{,}024$ 的可靠度排序、list size 常用 $8$），以及文獻年份（Arıkan–Telatar 2009、Tal–Vardy 2013 與 2015、Kudekar 等人 2017、Abbe–Sandon 2023、Arıkan 的 PAC codes 2019）。
- 1207：請使用者核對應用與文獻的細節。Convolutional codes：CCSDS 內層 memory $6$、$d_{\text{free}} = 10$，GSM 語音與 Wi-Fi（802.11a/g）的 puncturing 到 $2/3$ 或 $3/4$，3G 與 4G 資料通道用 turbo codes。Fountain codes：robust soliton 的額外 packets 數 $O\bigl(\sqrt k\ln(k/\epsilon)^2\bigr)$，Shokrollahi（2006）的截斷分布公式，MBMS 與 RFC 5053，RaptorQ（RFC 6330）在 $k$、$k + 1$、$k + 2$ 時的失敗機率約 $10^{-2}$、$10^{-4}$、$10^{-6}$，DNA Fountain 2017。Quantum：Shor 1995、Steane 與 Calderbank–Shor 1996、Kitaev 1997，Google 2024 surface code distance $3$、$5$、$7$ 每次約減半，Panteleev–Kalachev 2022，IBM 2024 的 $[[144, 12, 12]]$ 與 BP 為基礎的 decoder。

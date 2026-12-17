# up-to-you

> **少一點盤問，多一點判斷。**

`up-to-you` 是一個 autonomy-first 的 Agent Skill，適合已經把任務交給 Agent、不希望一直回答選擇題的人。

它保留 decision tree、依賴排序、codebase 探索、假設紀錄與驗證等嚴謹架構，但重新分配決策責任：

> **事實由 Agent 查；可逆決策由 Agent 做；真正有後果的承諾才交回使用者。**

## 與 grill-me 的差異

`grill-me` 適合你想親自把每個設計分支想清楚的時候；`up-to-you` 適合你已經授權 Agent 運用專業判斷，希望它直接完成工作的時候。

| | `grill-me` / `grilling` | `up-to-you` |
|---|---|---|
| 主要目的 | 壓力測試使用者的想法 | 發揮 Agent 的自主判斷 |
| 一般決策者 | 使用者 | Agent |
| 預設互動 | 多輪問題 | 零問題優先 |
| Codebase／工具查證 | Agent 負責 | Agent 負責 |
| 高風險決策 | 等使用者逐項確認 | 先完成安全部分，再集中問一次 |
| 最終產物 | 確認後的共同計畫 | 驗證過的成果與假設紀錄 |

兩者是互補關係，不是互相取代。

## 核心規則

- 使用者的目標與明確限制不可擅自改寫。
- 可以從檔案、程式碼、工具或既有慣例取得的資訊，不問使用者。
- 安全、標準、低成本、可回復的決策，由 Agent 直接決定。
- 不可逆、外部發布／傳送、正式部署、付費、權限、身分、機密或高風險決策才需要詢問。
- 預設問題額度為零；真的受阻時，將必要問題集中在一輪，並附上推薦答案。
- Agent 應先完成所有不受阻的工作，再提出最小必要問題。
- 實作後必須驗證，不能只提出建議就宣稱完成。

## v0.2.0 的決策與成本控制

先確認授權、範圍與操作目標，再依[決策矩陣](references/decision-policy.md)評估影響、可逆性與證據。容易復原代表可逆性高。證據充分可以提高判斷信心，但不能擴大授權。

Agent 會遵守指定的時間、Token、費用與重試限制，並預留驗證和回報的空間。同一操作預設最多重試兩次，每次都須有新證據或改變做法。若操作可能已經生效，先查證結果。額度不足時保留進度並說明尚未驗證的部分。這些規則由 Agent 遵循，精確用量與強制限額取決於執行工具。

## 何時啟用

| 使用者的說法 | 預期行為 |
|---|---|
| 「把報告縮成一頁，取捨你看著辦。」 | 保留必要數字，檢查頁數，交付草稿。 |
| 「列出兩個方案，我選完再做。」 | 比較方案並等使用者決定。 |
| 「這個 PR 如何？」 | 提供審查意見，保留原始檔案。 |
| 「匯出要快十倍，做法交給你，結果要逐位元組一致。」 | 自主選擇做法，先測量基準，驗證輸出並回報實際提升。 |

使用者委派判斷時，Agent 依序界定範圍與基準、查證事實與驗收條件、判斷決策權、在預算內執行、集中處理必要問題，最後驗證並交付。實際自動觸發取決於用戶端的技能選擇機制。

## 搭配其他技能

需要逐項討論時可使用 `grill-me`。使用者決定交辦後，再由 `up-to-you` 處理日常選擇。若同時要求大幅提升可量測的工程指標，可搭配 [delusional-prompts](https://github.com/rufushsu9987/delusional-prompts) 設定基準、必須維持的行為和停止條件。一般委派維持原有範圍。

## 安裝

此專案採單一 Skill 結構，`SKILL.md` 直接放在 repository 根目錄，讓 Skills CLI 能立即辨識，不需要再掃描巢狀目錄。

### 新版 Codex Skill 路徑

目前 Codex 會從 `.agents/skills` 載入本機 Skill，不是 `.codex/skills`：

| 範圍 | Codex 路徑 |
|---|---|
| Repository | `$REPO_ROOT/.agents/skills/<skill>/SKILL.md` |
| 使用者／全域 | `$HOME/.agents/skills/<skill>/SKILL.md` |
| 系統管理員 | `/etc/codex/skills/<skill>/SKILL.md` |

`$HOME/.codex/config.toml` 仍是 Codex 設定檔，但 `$HOME/.codex/skills` 已不是目前的使用者 Skill 掃描路徑。可參考 [Codex 官方 Skills 文件](https://developers.openai.com/codex/build-skills)。

### Orca 同時使用 Codex 與 Claude Code

Orca 會執行你選擇的 Agent CLI。建議全域安裝到 Codex 與 Claude Code，讓所有 Orca worktree 都能使用：

```bash
npx -y skills@latest add rufushsu9987/up-to-you \
  --skill up-to-you \
  --global \
  --agent codex \
  --agent claude-code \
  --yes \
  --copy
```

### 只安裝到 Codex

```bash
npx -y skills@latest add rufushsu9987/up-to-you \
  --skill up-to-you \
  --global \
  --agent codex \
  --yes \
  --copy
```

### 只安裝到 Claude Code

```bash
npx -y skills@latest add rufushsu9987/up-to-you \
  --skill up-to-you \
  --global \
  --agent claude-code \
  --yes \
  --copy
```

### Antigravity (`agy`)

```bash
npx -y skills@latest add rufushsu9987/up-to-you --skill up-to-you --global --agent antigravity --yes --copy
```

全域安裝位置為 `$HOME/.gemini/config/skills/up-to-you`。

只想安裝到目前 repository 時，請在 repository 根目錄執行並移除 `--global`。`npx -y` 與 `--yes` 會略過 npm 與 Skills CLI 的互動確認；`--copy` 可避免 IDE 管理環境中的 symlink 相容問題。

驗證全域安裝：

```bash
npx -y skills@latest list --global

test -f "$HOME/.agents/skills/up-to-you/SKILL.md" \
  && echo "Codex：已安裝於 $HOME/.agents/skills/up-to-you"

test -f "$HOME/.claude/skills/up-to-you/SKILL.md" \
  && echo "Claude Code：已安裝於 $HOME/.claude/skills/up-to-you"
```

若使用 project scope，請在 repository 根目錄檢查 `.agents/skills/up-to-you/SKILL.md`。

Codex 通常會自動偵測 Skill 變更。在 Codex CLI 或 IDE extension 中執行 `/skills`，或輸入 `$up-to-you`，即可確認是否可用；只有未出現時才需要重新啟動 Codex。

## 使用範例

```text
使用 up-to-you 優化這個 dashboard。維持現有技術棧，可以自行決定的不要問我，完成後告訴我重要決策與驗證結果。
```

```text
交給你決定架構並實作。只有涉及不可逆變更、正式發布或需要額外權限時才問我。
```

## 安全邊界

`up-to-you` 的目標是減少不必要的澄清，不是繞過授權。沒有明確授權時，Agent 不應自行刪除正式資料、公開發布、傳送訊息、正式部署、花費金錢或使用敏感憑證。

面對這類邊界，Agent 應先完成 dry run、patch、draft、測試、影響分析與 rollback plan，再只詢問那個真正需要授權的決策。

## Repository 結構

```text
SKILL.md
agents/
└── openai.yaml
references/
├── decision-policy.md
└── examples.md
evals/
├── README.md
├── cases.yaml
└── test_evaluate.py
scripts/
├── check_skill.py
└── evaluate.py
```

根目錄的 `SKILL.md` 是唯一入口；詳細判斷政策與範例則放在 `references/`，由 Agent 按需讀取。

## 驗證

```bash
python3 scripts/check_skill.py
```

[行為評測指南](evals/README.md)說明如何以 20 個案例逐一比較各模型啟用前後的平均提問數、完成率、越權率及通過率。離線測試使用模擬紀錄，實際模型表現需要另行蒐集並審查執行紀錄。

GitHub Actions 會執行 Skills CLI discovery，並分別測試 project scope 與 global scope 的 Codex 安裝。Global 測試會明確驗證 `$HOME/.agents/skills`，並拒絕舊的 `$HOME/.codex/skills` 路徑。

## 授權與致謝

本專案採 MIT License，並受 Matt Pocock 的 MIT 授權 [`grill-me` / `grilling`](https://github.com/mattpocock/skills) decision-tree workflow 啟發。`up-to-you` 是重新設計決策責任模型的獨立實作。

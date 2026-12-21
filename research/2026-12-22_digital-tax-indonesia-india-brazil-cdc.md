# 世界市場 一次データ 第11回：国外からデジタル教材を売るときの税と登録（インドネシア・インド）、ブラジル CDC 49条原文

- 対象タスク：T-006（世界市場スコアの未確認項目を一次情報で埋める）／残項目「インドネシア国外事業者基準・課税」「インド GST」「ブラジル CDC 原文」
- 確認日：2026-12-22（JST）／作成：research ジョブ
- 表記：【事実】＝出典に書かれている内容、【計算】＝出典の数値から当方が計算、【推測】＝当方の解釈。取得できない情報は【未確認】。
- 前回：`research/2026-12-21_legal-arab-ecommerce.md`（アラブ3か国）、`research/2026-12-20_legal-india-indonesia-ecommerce.md`、`research/2026-12-19_legal-uk-brazil-withdrawal.md`
- **注意：公開情報の整理であり、税務・法的助言ではない。販売国・価格・返金方針の確定（A-003・A-006）前に専門家の確認が必要。**

## 0. 結論（先に読む）
1. 【推測】インドネシアとインドは、自社で直接売ると税の対応が要る。特に**インドは売上の下限がなく、個人向けは1件目から登録が必要**とされる。
2. 【事実】販売代行型の Stripe Managed Payments は、国外からの販売について**インドネシアとインドの税対応を引き受ける国に含む**。**ブラジルと UAE は一覧にない**（その場合は売り手が自分で税対応する）。
3. 【事実】ブラジル CDC 49条の原文に、デジタル教材を除く例外は書かれていない。7日間の返金を前提に設計する。

## 1. インドネシア：付加価値税（PPN）と国外事業者の基準

**【事実】売り手が徴収者に指定される基準（PMSE）。** 出典：[国税総局 Information on VAT Collection](https://www.pajak.go.id/en/about-tax/digital)、[Stripe Tax インドネシア](https://docs.stripe.com/tax/supported-countries/asia-pacific/indonesia)（確認日 2026-12-22）
- 国内利用者との取引が年6億ルピア超または月5,000万ルピア超、または（および）国内のアクセス・利用者が年12,000超または月1,000超。
- 税率 12%、課税標準は支払額の 11/12。【計算】税抜価格に対して実質 11%（12% × 11/12）。
- 指定後は徴収・証憑の発行・翌月末までの納付と申告が必要。

**【事実】2026年の新制度 SPP-TDLN（財務大臣規則 PMK 49/2026）。** 出典：[国税総局 SPP-TDLN](https://www.pajak.go.id/en/about-tax/spp-tdln)、[国際告知 PDF](https://www.pajak.go.id/sites/default/files/2026-09/Indonesia%27s%20VAT%20Collection%20Mechanism%20for%20Cross-Border%20Digital%20Transactions%20%28SPP-TDLN%29.pdf)、[KPMG（2026年10月）](https://kpmg.com/us/en/taxnewsflash/news/2026/10/tnf-indonesia-new-vat-collection-procedures-for-cross-border-digital-transactions.html)、[PwC Indonesia](https://www.pwc.com/id/en/pwc-publications/services-publications/tax-publications/taxflash-2026-13.html)（確認日 2026-12-22）
- 銀行・決済機関などが、国外の売り手への支払いから VAT を差し引いて納める仕組み。新しい税・税率ではない。
- 売り手は**税込価格で販売する**。差し引かれる額は支払額の 11/111（KPMG・PwC）。【計算】税込価格の約 9.9%。
- PMSE の徴収者として既に VAT を徴収している取引は対象外。
- 金額の下限は、国税総局のページ・告知と PwC の解説に記載がない。基準未満の小さな売り手も対象になるかは【未確認】。
- **出典の食い違い**：発効日は国税総局と KPMG が 2026-09-25、PwC が 2026-07-20。当局の 2026-09-25 を採用。
- KPMG は、決済機関の指定は試行期間の終了後としており、実際に差し引きが始まっているかは【未確認】。

**【事実】国外の販売プラットフォームの代理人設置基準（商業大臣規則 31/2023）。** 出典：[法令データベース BPK 原文 PDF](https://peraturan.bpk.go.id/Download/322371/Permendag%2031%20Tahun%202023.pdf)（インドネシア語、確認日 2026-12-22）
- 18条：国外プラットフォーム（PPMSE）は、年1,000人以上の消費者と取引、年1,000個以上の配送、国内ネット利用者の1%以上のアクセス、などの基準に当たると国内代理人（KP3A）を指名する。
- 5条：国外の出店者（Pedagang）は、母国の営業許可（認証つき）を出し、商品説明をインドネシア語で書く。
- 19条：1点100米ドルの最低価格は国外からの「完成品」が対象で、FOB 価格（船積み時の価格）で定める。【推測】物の輸入を想定した規定で、デジタル教材には当たらない可能性が高い。
- 自社サイトだけで売る国外の売り手がプラットフォーム扱いになるかは、条文から明確でない。【未確認】

## 2. インド：GST（国外から提供する電子サービス＝OIDAR）

**【事実】** 出典：[CBIC（間接税当局）OIDAR 解説 2017年版](https://cbic-gst.gov.in/hindi/pdf/e-version-gst-fliers/OIDAR_online%20version_online%20version_20_July_2017.pdf)、[GST ポータル GSTR-5A FAQ](https://tutorial.gst.gov.in/userguide/returns/GSTR-5A_faq.htm)、[ICSI 会報 2026年7月（会社秘書役協会）](https://www.icsi.edu/media/webmodules/CSJ/July2026/21.pdf)、[RSM India（2023年改正）](https://www.rsm.global/india/sites/default/files/media/documents/3.%20RSM%20India%20Newsflash_GST%20on%20OIDAR%20-%20Recent%20Amendments.pdf)、[India Briefing（2026-04-07）](https://www.india-briefing.com/news/oidar-compliance-india-gst-registration-ntor-rules-gstr5a-digital-tax-43951.html/)（確認日 2026-12-22）
- 対象：CBIC の例では「録画動画とダウンロード PDF からなるオンライン講座」は OIDAR に**当たる**。電子書籍・自動配信の PDF も当たる。
- 登録：国外の売り手に売上の下限はなく、登録は義務（ICSI、India Briefing）。CBIC の解説では、専用の簡易登録（様式 REG-10）と、国内の代表者または納税を担う人の指名を求める。
- 税率：18%（ICSI）。RSM は「一般に18%、専門家の確認が必要」とする。
- 申告：GSTR-5A を毎月、翌月20日まで。**売上がない月も必要**。仕入税額控除は使えない。
- 仲介者が代金の回収などに関わる場合は、原則として仲介者が売り手とみなされる（CBIC）。
- **出典の食い違い**：2017年の CBIC 解説では「録画＋生の講師のサポート」は対象外。しかし 2023-10-01 から「人の関与が最小限」という条件が削除された（RSM・ICSI）。India Briefing（2026年）は今も生の授業を原則対象外と書く。【推測】講師サポートを付ければ対象外になる、とは考えない方がよい。
- IGST 法の条文そのものは今回取得していない。【未確認】

## 3. ブラジル：消費者保護法（CDC, Lei 8.078/1990）49条

**【事実】** 出典：[planalto.gov.br 統合版](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm)（ポルトガル語原文、確認日 2026-12-22）
- 事業所の外で結んだ商品・サービスの契約は、署名または受領から**7日以内**に取りやめできる。支払額は通貨価値の修正をして直ちに返す。
- デジタルコンテンツの例外も、インターネット契約への明示的な言及もない（電子商取引への適用は前々回の政令 7.962/2013 で確認済み）。

**【事実】裁判例（連邦直轄区高裁 TJDFT、少額裁判所の上訴部など）。**
- [Acórdão 2053005（2025-10-10）](https://www.conjur.com.br/wp-content/uploads/2025/10/TJ-DF-garante-reembolso-a-consumidor-por-curso-enganoso.html)：講座契約の5日後の取りやめを認め、全額返金。**返金しない条項と、取りやめ権を放棄させる条項は無効**。契約は対面の催しで結ばれたもので、オンライン販売の事例ではない。
- ネットで買った投資分析プログラムの返金を認めた例（2022-09-14）が[大学論文（UniCEUB, 2023）](https://repositorio.uniceub.br/jspui/bitstream/prefix/17158/1/22002038.pdf)に紹介されている。判決原本は【未確認】。
- 教材をすべて見た後の取りやめを認めるかどうかの裁判例は、今回見つかっていない。【未確認】

## 4. 比較：誰が税を扱うか

| 国 | 自社で直接売る場合 | Stripe Managed Payments の税対応（越境販売） |
|---|---|---|
| インドネシア | 基準超で徴収者に指定。基準未満でも決済機関が差し引く制度が 2026-09-25 発効 | 含む |
| インド | 下限なし・登録義務・毎月申告・18% | 含む |
| ブラジル | 国外デジタル販売の税は今回未調査【未確認】 | **一覧になし** |
| UAE | 今回未調査【未確認】 | **一覧になし** |
| サウジアラビア・エジプト | 今回未調査【未確認】 | 含む |

- 出典：[Managed Payments tax compliance](https://docs.stripe.com/payments/managed-payments/tax-compliance)（確認日 2026-12-22）
- 【事実】日本の事業者の**日本国内向け販売は税対応の対象外**で、売り手が自分で計算・申告する。
- 【計算】税込 19 米ドルで売る場合に含まれる税額：インド 19 × 18/118 ＝ 約2.90ドル、インドネシア 19 × 11/111 ＝ 約1.88ドル。19ドルは価格仮説で、未確定。

## 5. AI WORKS への反映（提案。スコアは変更しない）
- 【推測】英語版を世界に売ると、インドの購入者が1人でもいれば登録義務が生じうる。決済の比較（A-003）では「販売代行型を使う」か「税対応できない国には売らない設定にする」かを必須条件にする。
- 【推測】インドネシアでは税込表示が前提になる。価格表は国別に税込・税抜を切り替えられる設計にする（T-008 の設計条件に追加）。
- 【推測】ブラジル向けは、7日以内の無条件返金に加え、税対応の手段が別に要る。pt-BR の展開順位を決める前に、国外事業者への税を確認する。
- 返金しない条項や権利放棄の同意欄を、ブラジル向けの規約に使わない。

## 6. 未確認・次回候補
- ブラジルの国外デジタル販売への税（2026年からの消費税改革 CBS/IBS を含む）と、UAE の VAT。
- サウジ新・消費者保護法の官報原本と法番号。
- SPP-TDLN の実際の差し引き開始時期と、小規模な売り手の扱い。
- インド IGST 法の条文（2条16項・17項）の原文。
- Google Trends（取得経路の確認から）。

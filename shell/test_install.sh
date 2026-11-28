#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd -P "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
INSTALL="$ROOT_DIR/install.sh"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

fail() {
    echo "FAIL: $1" >&2
    exit 1
}

shopt -s nullglob
SKILL_FILES=("$ROOT_DIR"/*/SKILL.md)
EXPECTED="${#SKILL_FILES[@]}"
((EXPECTED > 0)) || fail "no skills found"

HOME="$TMP/dry" "$INSTALL" --dry-run > "$TMP/dry.log"
[[ ! -e "$TMP/dry/.agents/skills" ]] || fail "dry run created a directory"
grep -q 'would link' "$TMP/dry.log" || fail "dry run did not list links"

first_skill="$(basename "$(dirname "${SKILL_FILES[0]}")")"
mkdir -p "$TMP/all/.agents/skills/$first_skill"
printf 'keep me\n' > "$TMP/all/.agents/skills/$first_skill/marker"
mkdir -p "$TMP/all/.claude/skills"
ln -s "$TMP/all/wrong-target" "$TMP/all/.claude/skills/$first_skill"

HOME="$TMP/all" "$INSTALL" > "$TMP/install.log"
for target in "$TMP/all/.agents/skills" "$TMP/all/.claude/skills" "$TMP/all/.kiro/skills"; do
    for skill_file in "${SKILL_QSTÖÐ_HÈÂÚÚ[Ù\H
\[YHÚÚ[Ù[HHÚÚ[Û[YOH
\Ù[[YHÚÚ[Ù\H[ÏH\Ù]ÉÚÚ[Û[YHÖÈS[È	[ÈYYÚÚ[Ù\WHZ[[ÛÜXÝ[Î	[ÈÛBÛBXÚÝ\Ù\JTØ[ËYÙ[ËÜÚÚ[ËÉ\ÝÜÚÚ[XÚÝ\B
	ÈØXÚÝ\Ù\Ð_H
JHZ[^\Ý[È\XÝÜHØ\ÈÝXÚÙY\ÖÈYØXÚÝ\Ù\Ì_HWHZ[\XÝÜHXÚÝ\\ÈZ\ÜÚ[ÈÖÈ
Ø]ØXÚÝ\Ù\Ì_KÛX\Ù\HOHÙY\YHWHZ[XÚÝ\ÛÛ[Ø\ÈÝ\Ù\YXÚÝ\Û[ÏJTØ[ËÛ]YKÜÚÚ[ËÉ\ÝÜÚÚ[XÚÝ\B
	ÈØXÚÝ\Û[ÖÐ_H
JHZ[ÛÞ[[[ÈØ\ÈÝXÚÙY\ÖÈSØXÚÝ\Û[ÖÌ_HWHZ[ÛÞ[[[ÈXÚÝ\\ÈZ\ÜÚ[ÈÓQOHTØ[SÕSTÜ\X]ÙÈÜ\\H	Ó[ÜÈÜX]Y	ÈTÜ\X]ÙÈZ[\X][Ý[ÜX]Y[ÜÈÜ\\H	Ñ^\Ý[È]ÈXÚÙY\	ÈTÜ\X]ÙÈZ[\X][Ý[XYH[XÙ\ÜØ\HXÚÝ\ÈZÙ\\TÙKXÛÛXÝËYÙ[ËÜÚÚ[ËÉ\ÝÜÚÚ[[	Ü\Ù\WÈTÙKXÛÛXÝËYÙ[ËÜÚÚ[ËÉ\ÝÜÚÚ[ÛX\Ù\ÓQOHTÙKXÛÛXÝSÕSKYK\[TÙKXÛÛXÝÙÈÖÈYTÙKXÛÛXÝËYÙ[ËÜÚÚ[ËÉ\ÝÜÚÚ[WHZ[K\[Ú[ÙY^\Ý[È\XÝÜHÖÈ
Ø]TÙKXÛÛXÝËYÙ[ËÜÚÚ[ËÉ\ÝÜÚÚ[ÛX\Ù\HOH\Ù\HWHZ[K\[Ú[ÙY^\Ý[ÈÛÛ[Ü\\H	ÝÛÝ[XÚÈ\	ÈTÙKXÛÛXÝÙÈZ[K\[YÝ\ØÜXHXÚÝ\ÓQOHTÜÚ\YSÕSKXYÙ[Ü[ÛÙHKXYÙ[ÛÙ^Ù]Û[ÖÈSTÜÚ\YËYÙ[ËÜÚÚ[ËÉ\ÝÜÚÚ[WHZ[Ú\YYÙ[]Z\ÜÚ[ÈÖÈHYHTÜÚ\YËÛ]YKÜÚÚ[ÈWHZ[[Ù[XÝYÛ]YH]ÜX]YÖÈHYHTÜÚ\YËÚ\ËÜÚÚ[ÈWHZ[[Ù[XÝYÚ\È]ÜX]YYÓQOHTÚ[[YSÕSKXYÙ[[ÛÝÛÙ]Û[NÈ[Z[[ÛÝÛYÙ[Ø\ÈXØÙ\YBÓQOHTÛ\ÝSÕSK[\ÝXYÙ[ÈTØYÙ[ËÙÈÜ\\H	ÛÜ[ÛÙKÛÙ^Ý\ÛÜÙ[Z[KÛÜ[Ý	ÈTØYÙ[ËÙÈZ[Ú\YYÙ[\ÝZ\ÜÚ[È\Ú[SÕSÓÕÑTÜÚ[Ý\ÝÚ[Ý[ÚXÚÈ[[Ý[\\ÝÈ\ÜÙY
	VPÕQÈÚÚ[ÊH
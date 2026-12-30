#!/usr/bin/env bash
# 一键推送到 GitHub 并启用 Actions
# 用法：
#   方式 A（已安装 gh CLI）：gh auth login && gh auth setup-git && bash deploy/push-to-github.sh
#   方式 B（使用 PAT）：GITHUB_PAT=ghp_xxx bash deploy/push-to-github.sh
set -euo pipefail

REPO_OWNER="elmergareym909-web"
REPO_NAME="tesla-root-monitor"
CLEAN_URL="https://github.com/${REPO_OWNER}/${REPO_NAME}.git"
cd "$(dirname "$0")/.."

if [ -n "${GITHUB_PAT:-}" ]; then
  PUSH_URL="https://${GITHUB_PAT}@github.com/${REPO_OWNER}/${REPO_NAME}.git"
else
  PUSH_URL="${CLEAN_URL}"
fi

cleanup() {
  git remote set-url origin "${CLEAN_URL}"
}
trap cleanup EXIT

git remote set-url origin "${PUSH_URL}"
# 新建仓库带有自动生成的 README 初始提交，与本地独立根提交不兼容；
# 仅首次部署时使用 --force 覆盖该初始提交，之后不再需要。
git push -u --force origin main

echo "推送完成：https://github.com/${REPO_OWNER}/${REPO_NAME}/actions"
echo "首次可在 Actions 页面点击 Run workflow 立即验证 5000 次/小时配额。"

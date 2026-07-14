param(
  [string]$ProjectPath = (Get-Location).Path
)

$Source = Split-Path -Parent $MyInvocation.MyCommand.Path
$Target = Resolve-Path -LiteralPath $ProjectPath

Write-Host "Installing AI-SES drop-in files to: $Target"

$items = @(
  ".ai-spec",
  "AGENTS.md",
  "CLAUDE.md",
  ".cursor",
  ".trae",
  ".windsurfrules",
  "AI-SES-README.md",
  "AIDA-README.md",
  "internal",
  "cmd",
  "AIDA-FULLSTACK-README.md",
  "tests",
  "AIDA-TESTING-README.md",
  ".github",
  ".platform",
  "AIDA-PLATFORM-README.md",
  "AIDA-IDENTITY-README.md",
  "go.work",
  "package.json",
  ".editorconfig",
  "README.md",
  "docs",
  "scripts",
  "packages",
  "ANES-MONOREPO-README.md",
  "AI_EDITOR_MAPPING.md"
)

foreach ($item in $items) {
  $src = Join-Path $Source $item
  $dst = Join-Path $Target $item
  if (Test-Path -LiteralPath $src) {
    Copy-Item -LiteralPath $src -Destination $dst -Recurse -Force
  }
}

Write-Host "Done."
Write-Host "Codex/ZCode: AGENTS.md"
Write-Host "Claude Code: CLAUDE.md"
Write-Host "Cursor: .cursor/rules/ai-ses.mdc"
Write-Host "TRAE: paste .trae/AI_SES_PROJECT_RULES.md into Project Rules"
Write-Host "Windsurf: .windsurfrules"

param(
  [string]$Environment = "production",
  [string]$Role = "readonly",
  [switch]$DryRun
)

$Script = Join-Path $PSScriptRoot "bootstrap_identity.py"
if ($DryRun) {
  python $Script --environment $Environment --role $Role --dry-run
} else {
  python $Script --environment $Environment --role $Role
}

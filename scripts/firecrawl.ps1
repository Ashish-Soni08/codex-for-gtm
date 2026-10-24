# Project-local Firecrawl CLI. Uses the CLI's existing credential store.
$gtmCliPath = Join-Path $PSScriptRoot '..\.tools\firecrawl\node_modules\firecrawl-cli\dist\index.js'
if (-not (Test-Path -LiteralPath $gtmCliPath)) {
    throw 'Project-local Firecrawl is missing. See docs/firecrawl-access.md for the install command.'
}
& node $gtmCliPath @args
exit $LASTEXITCODE

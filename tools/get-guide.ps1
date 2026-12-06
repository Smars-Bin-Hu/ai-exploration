<#
.SYNOPSIS
  Download the Harness Guide PDFs from the public Guide repository's GitHub Release, into
  "AI Exploration\2 Ask the Harness Guide\Knowledge\pdf" of this clone (Windows PowerShell 5.1 or later).

.DESCRIPTION
  The Guide is kept in https://github.com/Smars-Bin-Hu/copilot-agentic-harness-guide . Each harness version
  gets a Release (tag "harness-<version>") with one zip of PDFs ("harness-guide-pdf-<version>.zip").
  No GitHub sign-in is needed: the repository is public.

  The script downloads that zip, shows what would change, and only with -Apply makes the pdf folder
  identical to the zip: new and changed PDFs are written, PDFs that are no longer in the zip are deleted.
  Nothing outside that one folder is touched. Then run .\tools\publish.ps1 to send it to SharePoint.

.PARAMETER Apply
  Really replace the PDFs. Without it nothing changes.
.PARAMETER Version
  A harness version such as 1.9.8. Default: the newest Release.

.EXAMPLE
  .\tools\get-guide.ps1                    # preview the newest Guide
  .\tools\get-guide.ps1 -Apply             # install it
  .\tools\get-guide.ps1 -Version 1.9.8     # preview one version
#>
[CmdletBinding()]
param(
    [switch]$Apply,
    [string]$Version
)
$ErrorActionPreference = 'Stop'
[Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12

$Owner   = 'Smars-Bin-Hu'
$RepoGH  = 'copilot-agentic-harness-guide'
$Pattern = 'harness-guide-pdf-*.zip'
$Repo    = Split-Path -Parent $PSScriptRoot
$Target  = Join-Path $Repo 'AI Exploration\2 Ask the Harness Guide\Knowledge\pdf'
$Headers = @{ 'User-Agent' = 'get-guide.ps1'; 'Accept' = 'application/vnd.github+json' }

if ($Version) {
    $url = "https://api.github.com/repos/$Owner/$RepoGH/releases/tags/harness-$($Version.TrimStart('v'))"
} else {
    $url = "https://api.github.com/repos/$Owner/$RepoGH/releases/latest"
}
try {
    $release = Invoke-RestMethod -Uri $url -Headers $Headers
} catch {
    throw "No Release found at $url ($($_.Exception.Message)). Open https://github.com/$Owner/$RepoGH/releases to see what exists."
}
$asset = @($release.assets | Where-Object { $_.name -like $Pattern }) | Select-Object -First 1
if (-not $asset) { throw "Release $($release.tag_name) has no file named $Pattern." }

$work = Join-Path ([System.IO.Path]::GetTempPath()) ("harness-guide-" + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $work | Out-Null
try {
    $zip = Join-Path $work $asset.name
    Write-Host "Downloading $($asset.name) ($([math]::Round($asset.size / 1MB, 1)) MB) from Release $($release.tag_name) ..."
    Invoke-WebRequest -Uri $asset.browser_download_url -OutFile $zip -Headers @{ 'User-Agent' = 'get-guide.ps1' } -UseBasicParsing
    $unzipped = Join-Path $work 'unzipped'
    Expand-Archive -LiteralPath $zip -DestinationPath $unzipped

    # The PDFs may sit at the top of the zip or inside one folder.
    $root = $unzipped
    $top = @(Get-ChildItem -LiteralPath $root -Force)
    if ($top.Count -eq 1 -and $top[0].PSIsContainer) { $root = $top[0].FullName }
    $new = @(Get-ChildItem -LiteralPath $root -Filter *.pdf -File)
    if ($new.Count -eq 0) { throw "The zip has no PDF in it. Nothing was changed." }

    $old = @()
    if (Test-Path -LiteralPath $Target) { $old = @(Get-ChildItem -LiteralPath $Target -File) }
    $oldByName = @{}; foreach ($f in $old) { $oldByName[$f.Name] = $f }
    $newNames = @{}; foreach ($f in $new) { $newNames[$f.Name] = $true }

    $add = @(); $change = @(); $same = 0
    foreach ($f in $new) {
        if (-not $oldByName.ContainsKey($f.Name)) { $add += $f.Name; continue }
        $h1 = (Get-FileHash -LiteralPath $f.FullName).Hash
        $h2 = (Get-FileHash -LiteralPath $oldByName[$f.Name].FullName).Hash
        if ($h1 -ne $h2) { $change += $f.Name } else { $same++ }
    }
    $remove = @($old | Where-Object { -not $newNames.ContainsKey($_.Name) } | ForEach-Object { $_.Name })

    Write-Host ""
    Write-Host "Guide $($release.tag_name) -> $Target"
    Write-Host ("  {0} new, {1} changed, {2} deleted, {3} unchanged" -f $add.Count, $change.Count, $remove.Count, $same)
    foreach ($n in $add)    { Write-Host "  + $n" -ForegroundColor Green }
    foreach ($n in $change) { Write-Host "  ~ $n" -ForegroundColor Yellow }
    foreach ($n in $remove) { Write-Host "  - $n" -ForegroundColor Red }

    if (-not $Apply) {
        Write-Host ""
        Write-Host "Preview only. Run again with -Apply to make these changes."
        return
    }
    if (($add.Count + $change.Count + $remove.Count) -eq 0) {
        Write-Host "Already up to date."
        return
    }
    New-Item -ItemType Directory -Path $Target -Force | Out-Null
    foreach ($n in $remove) { Remove-Item -LiteralPath (Join-Path $Target $n) -Force }
    foreach ($n in ($add + $change)) { Copy-Item -LiteralPath (Join-Path $root $n) -Destination (Join-Path $Target $n) -Force }
    Write-Host ""
    Write-Host "Done. Next: .\tools\publish.ps1 to send it to SharePoint."
} finally {
    Remove-Item -LiteralPath $work -Recurse -Force -ErrorAction SilentlyContinue
}

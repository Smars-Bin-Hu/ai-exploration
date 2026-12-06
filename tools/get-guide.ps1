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
.PARAMETER Force
  Install even when the zip has far fewer PDFs than the folder has now (normally refused, in case the zip is wrong).

  Behind a company proxy the script uses the computer's proxy and your Windows sign-in. If GitHub's API refuses
  (rate limit), set $env:GITHUB_TOKEN to a token and run again; nothing else needs it.

.EXAMPLE
  .\tools\get-guide.ps1                    # preview the newest Guide
  .\tools\get-guide.ps1 -Apply             # install it
  .\tools\get-guide.ps1 -Version 1.9.8     # preview one version
#>
[CmdletBinding()]
param(
    [switch]$Apply,
    [string]$Version,
    [switch]$Force
)
$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'   # Windows PowerShell 5.1 downloads much slower with the progress bar
[Net.WebRequest]::DefaultWebProxy.Credentials = [Net.CredentialCache]::DefaultNetworkCredentials
[Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12

$Owner   = 'Smars-Bin-Hu'
$RepoGH  = 'copilot-agentic-harness-guide'
$Pattern = 'harness-guide-pdf-*.zip'
$Repo    = Split-Path -Parent $PSScriptRoot
$Target  = Join-Path $Repo 'AI Exploration\2 Ask the Harness Guide\Knowledge\pdf'
$Headers = @{ 'User-Agent' = 'get-guide.ps1'; 'Accept' = 'application/vnd.github+json' }
if ($env:GITHUB_TOKEN) { $Headers['Authorization'] = "Bearer $env:GITHUB_TOKEN" }

if ($Version) {
    $v = $Version -replace '^(harness-)?v?', ''
    $url = "https://api.github.com/repos/$Owner/$RepoGH/releases/tags/harness-$v"
} else {
    $url = "https://api.github.com/repos/$Owner/$RepoGH/releases/latest"
}
try {
    $release = Invoke-RestMethod -Uri $url -Headers $Headers
} catch {
    $code = $null
    $msg = $_.Exception.Message
    if ($_.Exception.Response) { $code = [int]$_.Exception.Response.StatusCode }
    $why = switch ($code) {
        404     { 'no such Release' }
        403     { "GitHub refused (often its hourly limit for computers that are not signed in): set `$env:GITHUB_TOKEN, or wait an hour" }
        407     { 'the company proxy asked for a sign-in' }
        default { $msg }
    }
    throw "Could not read $url : $why. The Releases are listed at https://github.com/$Owner/$RepoGH/releases"
}
$asset = @($release.assets | Where-Object { $_.name -like $Pattern }) | Select-Object -First 1
if (-not $asset) { throw "Release $($release.tag_name) has no file named $Pattern." }

$work = Join-Path ([System.IO.Path]::GetTempPath()) ("harness-guide-" + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $work | Out-Null
try {
    $zip = Join-Path $work $asset.name
    Write-Host "Downloading $($asset.name) ($([math]::Round($asset.size / 1MB, 1)) MB) from Release $($release.tag_name) ..."
    Invoke-WebRequest -Uri $asset.browser_download_url -OutFile $zip -Headers @{ 'User-Agent' = 'get-guide.ps1' } -UseBasicParsing
    if ((Get-Item -LiteralPath $zip).Length -ne $asset.size) {
        throw "The download is $((Get-Item -LiteralPath $zip).Length) bytes, the Release says $($asset.size): a proxy may have blocked it. Nothing was changed."
    }
    $unzipped = Join-Path $work 'unzipped'
    Expand-Archive -LiteralPath $zip -DestinationPath $unzipped

    # The PDFs may sit at the top of the zip or inside one folder.
    $root = $unzipped
    $top = @(Get-ChildItem -LiteralPath $root -Force)
    if ($top.Count -eq 1 -and $top[0].PSIsContainer) { $root = $top[0].FullName }
    $new = @(Get-ChildItem -LiteralPath $root -Filter *.pdf -File)
    if ($new.Count -eq 0) { throw "The zip has no PDF in it. Nothing was changed." }

    $old = @()
    if (Test-Path -LiteralPath $Target) { $old = @(Get-ChildItem -LiteralPath $Target -Filter *.pdf -File) }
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
    if ($old.Count -gt 0 -and $new.Count -lt [math]::Ceiling($old.Count / 2) -and -not $Force) {
        throw "The zip has $($new.Count) PDFs, the folder has $($old.Count) now. If that is right, run again with -Force. Nothing was changed."
    }

    # Swap the whole folder at once: either the new set is in place, or nothing changed. Renaming a folder
    # fails while a file in it is open (Acrobat, OneDrive), before anything is replaced.
    $parent = Split-Path -Parent $Target
    New-Item -ItemType Directory -Path $parent -Force | Out-Null
    $staged = Join-Path $parent 'pdf.new'
    $backup = Join-Path $parent 'pdf.old'
    foreach ($d in @($staged, $backup)) { if (Test-Path -LiteralPath $d) { Remove-Item -LiteralPath $d -Recurse -Force } }
    New-Item -ItemType Directory -Path $staged | Out-Null
    foreach ($f in $new) { Copy-Item -LiteralPath $f.FullName -Destination (Join-Path $staged $f.Name) }
    if (Test-Path -LiteralPath $Target) {
        try {
            Rename-Item -LiteralPath $Target -NewName 'pdf.old'
        } catch {
            Remove-Item -LiteralPath $staged -Recurse -Force -ErrorAction SilentlyContinue
            throw "Could not replace $Target : a file in it is probably open (Acrobat, Explorer preview, OneDrive). Close it and run again. Nothing was changed."
        }
    }
    Rename-Item -LiteralPath $staged -NewName 'pdf'
    if (Test-Path -LiteralPath $backup) { Remove-Item -LiteralPath $backup -Recurse -Force -ErrorAction SilentlyContinue }
    Write-Host ""
    Write-Host "Done: $($new.Count) PDFs of $($release.tag_name). Next: .\tools\publish.ps1 to send them to SharePoint."
} finally {
    Remove-Item -LiteralPath $work -Recurse -Force -ErrorAction SilentlyContinue
}

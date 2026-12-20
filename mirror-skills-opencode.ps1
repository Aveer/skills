[CmdletBinding(SupportsShouldProcess = $true, ConfirmImpact = 'Medium')]
param(
    [string]$RepoPath,
    [string]$TargetPath = (Join-Path $env:USERPROFILE '.config\opencode\skills'),
    [switch]$Check,
    [switch]$Reconcile,
    [string[]]$IncludeSkill = @()
)
$ErrorActionPreference = 'Stop'
# Windows PowerShell 5.1 can leave PSScriptRoot empty during -File parameter binding.
if (-not $PSBoundParameters.ContainsKey('RepoPath')) { $RepoPath = $PSScriptRoot }
$params = @{
    Profile = 'opencode'
    RepoPath = $RepoPath
    TargetPath = $TargetPath
    Check = $Check
    Reconcile = $Reconcile
    IncludeSkill = $IncludeSkill
}
if ($PSBoundParameters.ContainsKey('WhatIf')) { $params.WhatIf = $PSBoundParameters['WhatIf'] }
if ($PSBoundParameters.ContainsKey('Confirm')) { $params.Confirm = $PSBoundParameters['Confirm'] }
& (Join-Path $PSScriptRoot 'mirror-skills.ps1') @params

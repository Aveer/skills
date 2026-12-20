#requires -Version 5.1
<#
.SYNOPSIS
Count Windows Search results for existing local folders without retrieving file rows.
.DESCRIPTION
Outputs only a scope number, UTC time, count and query status. Scope numbers follow
input order. Compare only disjoint scopes. Results describe the current user's view
of the catalog, including pending removals. No indexing rules are changed.
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory, Position=0)]
    [ValidateCount(1,64)]
    [string[]]$LiteralPath
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
if ([Environment]::OSVersion.Platform -ne [PlatformID]::Win32NT) {
    throw 'Windows Search is required.'
}

$folders = for ($i = 0; $i -lt $LiteralPath.Count; $i++) {
    $path = $LiteralPath[$i]
    if ($path -notmatch '^[A-Za-z]:[\\/]' -or $path -match '[\x00-\x1f]') {
        throw "Scope $($i+1) requires a local absolute path."
    }
    $drive = [System.IO.DriveInfo]::new($path.Substring(0, 3))
    if ($drive.DriveType -ne [IO.DriveType]::Fixed) { throw "Scope $($i+1) requires a fixed drive." }
    $folder = Get-Item -LiteralPath $path -Force
    if ($folder -isnot [IO.DirectoryInfo]) { throw "Scope $($i+1) must be a directory." }
    for ($parent = $folder; $null -ne $parent; $parent = $parent.Parent) {
        if ($parent.Attributes -band [IO.FileAttributes]::ReparsePoint) {
            throw "Scope $($i+1) crosses a link or other reparse point."
        }
    }
    $folder.FullName
}

$connection = New-Object -ComObject ADODB.Connection
try {
    $connection.Open("Provider=Search.CollatorDSO;Extended Properties='Application=Windows';")
    $connection.CommandTimeout = 10
    $index = 0
    foreach ($folder in $folders) {
        $index++
        $escaped = $folder.Replace("'", "''")
        $rows = $connection.Execute("SELECT System.ItemUrl FROM SystemIndex WHERE SCOPE='file:$escaped'")
        try {
            $status = [int]$rows.Properties.Item('Rowset Query Status').Value
            $count = $rows.Properties.Item('Results Found').Value
            [pscustomobject]@{
                Scope = $index
                UTC = [datetime]::UtcNow.ToString('o')
                QueryStatus = $status
                Results = if ($status -eq 2 -and $null -ne $count -and $count -ge 0) { [long]$count } else { $null }
            }
        } finally {
            $rows.Close()
        }
    }
} finally {
    if ($connection.State -ne 0) { $connection.Close() }
}

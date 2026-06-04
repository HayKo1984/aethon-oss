param(
    [string]$MemoryDir = "$PSScriptRoot\..\examples\memory"
)

$resolved = Resolve-Path -LiteralPath $MemoryDir
$files = Get-ChildItem -Path $resolved -Filter '*.md' | Sort-Object Name

for ($i = 0; $i -lt $files.Count; $i++) {
    $file = $files[$i]
    $content = Get-Content -LiteralPath $file.FullName -Raw

    $links = @()
    if ($i -gt 0) {
        $prev = [IO.Path]::GetFileNameWithoutExtension($files[$i - 1].Name)
        $links += "[[memory/$prev|Previous Day]]"
    }
    if ($i -lt $files.Count - 1) {
        $next = [IO.Path]::GetFileNameWithoutExtension($files[$i + 1].Name)
        $links += "[[memory/$next|Next Day]]"
    }

    $linkLine = $links -join ' | '
    $pattern = '(?s)^(#\s+\d{4}-\d{2}-\d{2}[^\r\n]*)(\r?\n)(?:\r?\n)?(?:\[\[memory/\d{4}-\d{2}-\d{2}\|Previous Day\]\](?:\s+\|\s+\[\[memory/\d{4}-\d{2}-\d{2}\|Next Day\]\])?|\[\[memory/\d{4}-\d{2}-\d{2}\|Next Day\]\])?(?:\r?\n)?'
    $replacement = '$1' + "`r`n`r`n" + $linkLine + "`r`n`r`n"
    $updated = [regex]::Replace($content, $pattern, $replacement, 1)

    Set-Content -LiteralPath $file.FullName -Value $updated -Encoding UTF8
}

Write-Host "Linked $($files.Count) memory day files."

# Tải lẻ 1 cuốn sách (hoặc 1 ngăn) từ Tủ Sách P&N (GitHub)
# Cách dùng:
#   .\lay-sach.ps1 -Path "01-san-xuat-video-a2-brand/a2-03-script"
#   .\lay-sach.ps1 -Path "01-san-xuat-video-a2-brand" -Dest ".\my-skills"

param(
  [Parameter(Mandatory = $true)]
  [string]$Path,
  [string]$Repo = "https://github.com/GiaHuaxWho/pn-skill-library.git",
  [string]$Dest = ".\pn-skills"
)

$ErrorActionPreference = "Stop"

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
  throw "Cần cài Git trước khi chạy script này."
}

$tmp = Join-Path $env:TEMP ("pn-skill-dl-" + [guid]::NewGuid().ToString("N").Substring(0, 8))
Write-Host "Đang kéo riêng mục '$Path' từ $Repo ..."
git clone --depth 1 --filter=blob:none --sparse $Repo $tmp | Out-Null
Push-Location $tmp
try {
  git sparse-checkout set $Path config | Out-Null
} finally {
  Pop-Location
}

$srcFull = Join-Path $tmp ($Path -replace '/', '\')
if (-not (Test-Path $srcFull)) {
  Remove-Item -Recurse -Force $tmp -ErrorAction SilentlyContinue
  throw "Không tìm thấy đường dẫn '$Path' trong tủ sách."
}

New-Item -ItemType Directory -Force -Path $Dest | Out-Null
$leaf = Split-Path $srcFull -Leaf
$target = Join-Path $Dest $leaf
if (Test-Path $target) { Remove-Item -Recurse -Force $target }
Copy-Item -Recurse -Force $srcFull $target

# Kèm file cấu hình mẫu để làm bước 2 trong README
$cfg = Join-Path $tmp "config\workspace.example.json"
if (Test-Path $cfg) {
  $cfgDir = Join-Path $Dest "config"
  New-Item -ItemType Directory -Force -Path $cfgDir | Out-Null
  Copy-Item -Force $cfg $cfgDir
}
Remove-Item -Recurse -Force $tmp -ErrorAction SilentlyContinue

Write-Host "Xong! Đã tải '$leaf' về: $((Resolve-Path $target).Path)"

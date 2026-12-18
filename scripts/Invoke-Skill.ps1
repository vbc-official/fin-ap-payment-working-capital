<#
.SYNOPSIS
PowerShell runner for standalone skill repository fin-ap-payment-working-capital.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/fin-ap-payment-working-capital'
)

$ErrorActionPreference = 'Stop'
$SkillId = '232'
$SkillSlug = 'fin-ap-payment-working-capital'
$RepoUrl = 'https://github.com/vbc-official/fin-ap-payment-working-capital.git'

$RequiredInputs = @(
    @{ Field = 'Sổ chi tiết phải trả TK 331'; Detail = 'Danh sách nhà cung cấp, điều khoản thanh toán (Net 30/45/60), chiết khấu trả sớm, ngày đến hạn hóa đơn.' },
    @{ Field = 'Số liệu Tồn kho & Giá vốn'; Detail = 'Giá trị hàng tồn kho đầu kỳ - cuối kỳ và Tổng giá vốn hàng bán (COGS) trong kỳ.' },
    @{ Field = 'Số liệu Phải thu & Doanh thu'; Detail = 'Số dư phải thu bình quân và doanh thu bán chịu để tính đồng bộ DSO.' },
    @{ Field = 'Chi phí vốn ngắn hạn (WACC / Lãi vay)'; Detail = 'Lãi suất vay vốn lưu động hiện tại của doanh nghiệp để đánh giá lợi ích của chiết khấu thanh toán sớm.' }
)
$Checklist = @(
    'Bảng phân tích Vốn lưu động và Chu kỳ chuyển đổi tiền mặt (CCC Diagnostic Model).',
    'Lịch thanh toán nhà cung cấp (AP Payment Schedule) gắn với quy trình đối chiếu 3 chiều.',
    'Bảng tính đánh giá hiệu quả Chiết khấu thanh toán sớm vs Chi phí lãi vay.',
    'Kế hoạch hành động rút ngắn CCC và mục tiêu giải phóng tiền mặt theo quý.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Tối ưu chu kỳ phải trả (AP) và vòng quay vốn lưu động (CCC)'
            Category = 'Tài chính Doanh nghiệp, Dòng tiền & Gọi vốn'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}

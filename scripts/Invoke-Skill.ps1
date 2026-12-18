<#
.SYNOPSIS
PowerShell runner for standalone skill repository fnb-franchise-fnb-manual-pack.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal', 'Playbook')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/fnb-franchise-fnb-manual-pack'
)

$ErrorActionPreference = 'Stop'
$SkillId = '320'
$SkillSlug = 'fnb-franchise-fnb-manual-pack'
$RepoUrl = 'https://github.com/vbc-official/fnb-franchise-fnb-manual-pack.git'

$RequiredInputs = @(
    @{ Field = 'Mô hình kinh doanh & USP'; Detail = 'Mô tả khái niệm thương hiệu (Cafe, Trà sữa, Quán ăn nhanh, Nhà hàng), tệp khách hàng mục tiêu và lợi thế cạnh tranh cốt lõi.' },
    @{ Field = 'Yêu cầu mặt bằng & đầu tư'; Detail = 'Diện tích tối thiểu/tối ưu, mặt tiền, công suất điện nước và dự toán tổng vốn đầu tư (CapEx) của 1 cửa hàng chuẩn.' },
    @{ Field = 'Hệ thống SOP & công thức hiện có'; Detail = 'Tài liệu công thức món, quy trình phục vụ, thu ngân, vệ sinh và danh mục máy móc thiết bị đang áp dụng.' },
    @{ Field = 'Chính sách cung ứng độc quyền'; Detail = 'Danh mục nguyên liệu cốt lõi (sốt, bột, trà, cà phê, bao bì) bắt buộc nhập từ bên nhượng quyền và danh mục được phép tự mua tại địa phương.' }
)
$Checklist = @(
    'Khung mục lục chi tiết 7 chương của Bộ Cẩm nang Vận hành Nhượng quyền (Franchise Operations Manual).',
    'Lộ trình 60 ngày triển khai mở mới cửa hàng nhượng quyền (Pre-opening Gantt Chart).',
    'Phiếu chấm điểm kiểm tra chất lượng cửa hàng nhượng quyền (Franchise Audit Scorecard 100 điểm).',
    'Checklist điều kiện pháp lý nhượng quyền tại Việt Nam (hoạt động >= 1 năm, nhãn hiệu, FDD 15 ngày).'
)

$WorkflowSteps = @(
    @{ Step = 'Hoạch định cấu trúc 7 chương của Bộ Cẩm nang Vận hành Nhượng quyền'; Actions = @('Thiết kế mục lục chuẩn gồm 7 phần: 1. Giới thiệu thương hiệu & Nghĩa vụ các bên -> 2. Tiêu chuẩn mặt bằng, thiết kế & Setup khai trương -> 3. Tuyển dụng & Đào tạo nhân sự -> 4. Quy trình vận hành hằng ngày (Mở/Đóng ca, Phục vụ, Thu ngân) -> 5. Công thức chuẩn & Kiểm soát chất lượng ATTP -> 6. Chuỗi cung ứng & Đặt hàng -> 7. Marketing địa phương & Kiểm tra tuân thủ (Audit).', 'Xây dựng cơ chế bảo mật tài liệu (đóng dấu bản quyền, đánh số serial riêng cho từng đối tác nhận quyền và yêu cầu hoàn trả khi chấm dứt hợp đồng).') },
    @{ Step = 'Chuẩn hóa quy trình Tiền khai trương (Pre-opening Checklist) và Thiết kế'; Actions = @('Lập lộ trình Gantt Chart 45-60 ngày từ lúc ký hợp đồng đến ngày khai trương (khảo sát mặt bằng, duyệt bản vẽ 3D, thi công, lắp đặt máy móc, xin giấy phép ATTP, đào tạo và chạy thử Soft Opening).', 'Quy định bộ nhận diện thương hiệu (Brand Guidelines): bảng hiệu, đồng phục, ánh sáng, âm nhạc và cách bài trí quầy kệ.') },
    @{ Step = 'Hệ thống hóa Công thức, Thiết bị và Quy định Nguồn cung (Supply Chain)'; Actions = @('Phân tách rõ 2 nhóm nguyên liệu: Nhóm cốt lõi (Core/Proprietary SKUs) bắt buộc nhập 100% từ tổng công ty để giữ đồng nhất hương vị, và Nhóm tươi sống địa phương (Local Fresh) phải đạt tiêu chuẩn kỹ thuật quy định.', 'Đưa toàn bộ thẻ công thức chuẩn, thông số cài đặt máy móc và quy trình vệ sinh thiết bị vào chương chuyên môn.') },
    @{ Step = 'Thiết lập hệ thống Kiểm tra chất lượng (Franchise Audit & Mystery Shopper)'; Actions = @('Xây dựng Bộ tiêu chuẩn chấm điểm Audit cửa hàng (100 điểm) chia theo 4 nhóm: Chất lượng sản phẩm (40%), Vệ sinh ATTP (30%), Dịch vụ khách hàng (20%), Nhận diện & POS (10%).', 'Quy định rõ chế tài xử lý vi phạm theo cấp độ (Nhắc nhở -> Phạt vi phạm hợp đồng -> Đình chỉ cung cấp hàng/Chấm dứt quyền sử dụng thương hiệu nếu tái phạm lỗi nghiêm trọng như tự ý pha trộn nguyên liệu ngoài).') },
    @{ Step = 'Chuẩn bị Bản giới thiệu nhượng quyền (FDD) và Quy trình cập nhật'; Actions = @('Hoàn thiện Bản giới thiệu nhượng quyền thương mại đúng mẫu phụ lục Nghị định 35/2006/NĐ-CP để giao cho đối tác ít nhất 15 ngày làm việc trước khi ký hợp đồng.', 'Thiết lập quy trình cập nhật Cẩm nang định kỳ (Manual Revision Log) khi ra mắt món mới hoặc thay đổi phần mềm POS.') }
)
$Rules = @(
    'Thời hạn cung cấp thông tin pháp lý bắt buộc (Nghị định 35/2006/NĐ-CP): Bên nhượng quyền phải gửi Bản giới thiệu nhượng quyền thương mại cho bên dự kiến nhận quyền chậm nhất 15 ngày làm việc trước khi ký hợp đồng.',
    'Điều kiện tiên quyết để nhượng quyền hợp pháp tại Việt Nam: Hệ thống kinh doanh dự định dùng để nhượng quyền phải đã hoạt động ít nhất 01 năm.',
    'Ngưỡng đạt chuẩn kiểm tra định kỳ (Audit Pass Score): Tối thiểu 85/100 điểm và không mắc bất kỳ lỗi ''Điểm liệt'' (Zero-Tolerance) nào về ATTP hoặc bán hàng ngoài luồng.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Biên soạn Bộ cẩm nang vận hành nhượng quyền thương hiệu F&B'
            Category = 'F&B, Nhà hàng, Khách sạn & Du lịch'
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
    'Playbook' {
        Write-Output "Playbook for $SkillSlug ($SkillId)"
        for ($i = 0; $i -lt $WorkflowSteps.Count; $i++) {
            Write-Output ("{0}. {1}" -f ($i + 1), $WorkflowSteps[$i].Step)
            foreach ($act in $WorkflowSteps[$i].Actions) { Write-Output "   - $act" }
        }
        Write-Output "Rules:"
        foreach ($r in $Rules) { Write-Output "  * $r" }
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

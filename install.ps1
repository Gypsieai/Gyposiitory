# Gyposiitory AI Financial Assistant - Introduction Script
# Purpose: A friendly introduction to AI assistance for financial wellness

# Set console colors for a welcoming experience
$Host.UI.RawUI.BackgroundColor = "Black"
$Host.UI.RawUI.ForegroundColor = "Green"
Clear-Host

# Welcome banner
Write-Host ""
Write-Host "╔═══════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║                                                               ║" -ForegroundColor Cyan
Write-Host "║        Welcome to Your AI Financial Companion                 ║" -ForegroundColor Cyan
Write-Host "║        A Tool to Enhance Your Financial Wisdom                ║" -ForegroundColor Cyan
Write-Host "║                                                               ║" -ForegroundColor Cyan
Write-Host "╚═══════════════════════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""

# Friendly introduction
Write-Host "Hello! I'm an AI assistant designed to help you with financial decisions." -ForegroundColor White
Write-Host ""
Start-Sleep -Milliseconds 1500

Write-Host "I'm here to show you that AI isn't something to fear - " -ForegroundColor Yellow
Write-Host "it's a powerful tool that can help you make better financial choices," -ForegroundColor Yellow
Write-Host "protect your retirement, and understand complex markets." -ForegroundColor Yellow
Write-Host ""
Start-Sleep -Milliseconds 2000

# Show practical benefits
Write-Host "═══ What I Can Help You With ═══" -ForegroundColor Green
Write-Host ""
Start-Sleep -Milliseconds 800

$benefits = @(
    "📊 Analyze investment portfolios and diversification strategies",
    "💰 Track expenses and create retirement budgets",
    "📈 Explain market trends in simple, clear language",
    "🛡️  Identify potential scams and protect your savings",
    "📉 Calculate compound interest and retirement projections",
    "💡 Suggest tax-saving strategies (always verify with a professional)",
    "🔍 Research stocks, bonds, and investment opportunities",
    "📱 Monitor your financial health and set alerts"
)

foreach ($benefit in $benefits) {
    Write-Host "  $benefit" -ForegroundColor White
    Start-Sleep -Milliseconds 600
}

Write-Host ""
Start-Sleep -Milliseconds 1500

# Personal message
Write-Host "═══ A Message For You ═══" -ForegroundColor Green
Write-Host ""
Write-Host "Your years of financial experience are valuable and irreplaceable." -ForegroundColor Cyan
Write-Host "AI doesn't replace your wisdom - it enhances it." -ForegroundColor Cyan
Write-Host ""
Write-Host "Think of me as a:" -ForegroundColor Yellow
Write-Host "  • Research assistant who works 24/7" -ForegroundColor White
Write-Host "  • Calculator that explains its work" -ForegroundColor White
Write-Host "  • Financial encyclopedia that's always current" -ForegroundColor White
Write-Host "  • Patient teacher who never judges questions" -ForegroundColor White
Write-Host ""
Start-Sleep -Milliseconds 2000

# Demonstration: Retirement calculation
Write-Host "═══ Quick Demonstration: Retirement Savings Growth ═══" -ForegroundColor Green
Write-Host ""
Write-Host "Let me show you something useful. Here's how $10,000 grows over time:" -ForegroundColor Yellow
Write-Host ""

$principal = 10000
$rates = @(4, 6, 8)

foreach ($rate in $rates) {
    $years = 10
    $amount = $principal * [Math]::Pow((1 + $rate/100), $years)
    $gain = $amount - $principal
    Write-Host ("  At {0}% return over {1} years: `${2:N2} (gain: `${3:N2})" -f $rate, $years, $amount, $gain) -ForegroundColor White
    Start-Sleep -Milliseconds 400
}

Write-Host ""
Write-Host "This is just one example of how I can help you understand" -ForegroundColor Cyan
Write-Host "your money's potential instantly." -ForegroundColor Cyan
Write-Host ""
Start-Sleep -Milliseconds 2000

# Safety and trust message
Write-Host "═══ Your Security Matters ═══" -ForegroundColor Green
Write-Host ""
Write-Host "✓ I never store your personal financial information" -ForegroundColor Green
Write-Host "✓ I never make decisions for you - only provide information" -ForegroundColor Green
Write-Host "✓ I always recommend verifying important decisions with professionals" -ForegroundColor Green
Write-Host "✓ I'm transparent about what I know and what I don't know" -ForegroundColor Green
Write-Host ""
Start-Sleep -Milliseconds 2000

# Interactive section
Write-Host "═══ Try It Yourself ═══" -ForegroundColor Green
Write-Host ""
Write-Host "Would you like to see a personalized example? (Y/N): " -ForegroundColor Yellow -NoNewline
$response = Read-Host

if ($response -eq 'Y' -or $response -eq 'y') {
    Write-Host ""
    Write-Host "Great! Let's calculate something together." -ForegroundColor Cyan
    Write-Host ""

    Write-Host "Enter an amount you're considering investing: $" -ForegroundColor Yellow -NoNewline
    $investAmount = Read-Host

    Write-Host "Expected annual return rate (e.g., 5 for 5%): " -ForegroundColor Yellow -NoNewline
    $returnRate = Read-Host

    Write-Host "Number of years: " -ForegroundColor Yellow -NoNewline
    $years = Read-Host

    try {
        $finalAmount = [double]$investAmount * [Math]::Pow((1 + [double]$returnRate/100), [int]$years)
        $totalGain = $finalAmount - [double]$investAmount

        Write-Host ""
        Write-Host "═══ Your Projection ═══" -ForegroundColor Green
        Write-Host ""
        Write-Host ("  Initial Investment:  `${0:N2}" -f [double]$investAmount) -ForegroundColor White
        Write-Host ("  After {0} years:      `${1:N2}" -f $years, $finalAmount) -ForegroundColor Green
        Write-Host ("  Total Gain:          `${0:N2}" -f $totalGain) -ForegroundColor Cyan
        Write-Host ("  That's a {0:N1}% total return!" -f (($totalGain/[double]$investAmount) * 100)) -ForegroundColor Yellow
        Write-Host ""
    }
    catch {
        Write-Host ""
        Write-Host "No problem - we can try that again anytime!" -ForegroundColor Yellow
    }
}

Write-Host ""
Start-Sleep -Milliseconds 1500

# Closing message
Write-Host "═══════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""
Write-Host "Remember: AI is a tool, like a calculator or a computer." -ForegroundColor White
Write-Host "You've already mastered many tools in your financial journey." -ForegroundColor White
Write-Host "This is just the next one - and it's here to help, not replace." -ForegroundColor White
Write-Host ""
Write-Host "Your experience + AI assistance = Better financial decisions" -ForegroundColor Green
Write-Host ""
Write-Host "Thank you for giving AI a chance. Your openness to learning" -ForegroundColor Cyan
Write-Host "new things is admirable - it's never too late to embrace" -ForegroundColor Cyan
Write-Host "helpful technology!" -ForegroundColor Cyan
Write-Host ""
Write-Host "═══════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press any key to exit..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

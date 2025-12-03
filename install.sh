#!/bin/bash
# Gyposiitory AI Financial Assistant - Introduction Script
# Purpose: A friendly introduction to AI assistance for financial wellness
# Compatible with macOS, Linux, and Unix-based systems

# Color definitions
CYAN='\033[0;36m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
WHITE='\033[1;37m'
GRAY='\033[0;37m'
NC='\033[0m' # No Color
BOLD='\033[1m'

# Clear screen
clear

# Welcome banner
echo ""
echo -e "${CYAN}╔═══════════════════════════════════════════════════════════════╗${NC}"
echo -e "${CYAN}║                                                               ║${NC}"
echo -e "${CYAN}║        Welcome to Your AI Financial Companion                 ║${NC}"
echo -e "${CYAN}║        A Tool to Enhance Your Financial Wisdom                ║${NC}"
echo -e "${CYAN}║                                                               ║${NC}"
echo -e "${CYAN}╚═══════════════════════════════════════════════════════════════╝${NC}"
echo ""

# Friendly introduction
echo -e "${WHITE}Hello! I'm an AI assistant designed to help you with financial decisions.${NC}"
echo ""
sleep 1.5

echo -e "${YELLOW}I'm here to show you that AI isn't something to fear -${NC}"
echo -e "${YELLOW}it's a powerful tool that can help you make better financial choices,${NC}"
echo -e "${YELLOW}protect your retirement, and understand complex markets.${NC}"
echo ""
sleep 2

# Show practical benefits
echo -e "${GREEN}═══ What I Can Help You With ═══${NC}"
echo ""
sleep 0.8

benefits=(
    "📊 Analyze investment portfolios and diversification strategies"
    "💰 Track expenses and create retirement budgets"
    "📈 Explain market trends in simple, clear language"
    "🛡️  Identify potential scams and protect your savings"
    "📉 Calculate compound interest and retirement projections"
    "💡 Suggest tax-saving strategies (always verify with a professional)"
    "🔍 Research stocks, bonds, and investment opportunities"
    "📱 Monitor your financial health and set alerts"
)

for benefit in "${benefits[@]}"; do
    echo -e "  ${WHITE}$benefit${NC}"
    sleep 0.6
done

echo ""
sleep 1.5

# Personal message
echo -e "${GREEN}═══ A Message For You ═══${NC}"
echo ""
echo -e "${CYAN}Your years of financial experience are valuable and irreplaceable.${NC}"
echo -e "${CYAN}AI doesn't replace your wisdom - it enhances it.${NC}"
echo ""
echo -e "${YELLOW}Think of me as a:${NC}"
echo -e "  ${WHITE}• Research assistant who works 24/7${NC}"
echo -e "  ${WHITE}• Calculator that explains its work${NC}"
echo -e "  ${WHITE}• Financial encyclopedia that's always current${NC}"
echo -e "  ${WHITE}• Patient teacher who never judges questions${NC}"
echo ""
sleep 2

# Demonstration: Retirement calculation
echo -e "${GREEN}═══ Quick Demonstration: Retirement Savings Growth ═══${NC}"
echo ""
echo -e "${YELLOW}Let me show you something useful. Here's how \$10,000 grows over time:${NC}"
echo ""

principal=10000
rates=(4 6 8)

for rate in "${rates[@]}"; do
    years=10
    # Calculate compound interest using bc for floating point
    amount=$(echo "scale=2; $principal * e(l(1 + $rate/100) * $years)" | bc -l)
    gain=$(echo "scale=2; $amount - $principal" | bc)
    printf "  ${WHITE}At %d%% return over %d years: \$%.2f (gain: \$%.2f)${NC}\n" $rate $years $amount $gain
    sleep 0.4
done

echo ""
echo -e "${CYAN}This is just one example of how I can help you understand${NC}"
echo -e "${CYAN}your money's potential instantly.${NC}"
echo ""
sleep 2

# Safety and trust message
echo -e "${GREEN}═══ Your Security Matters ═══${NC}"
echo ""
echo -e "${GREEN}✓ I never store your personal financial information${NC}"
echo -e "${GREEN}✓ I never make decisions for you - only provide information${NC}"
echo -e "${GREEN}✓ I always recommend verifying important decisions with professionals${NC}"
echo -e "${GREEN}✓ I'm transparent about what I know and what I don't know${NC}"
echo ""
sleep 2

# Interactive section
echo -e "${GREEN}═══ Try It Yourself ═══${NC}"
echo ""
echo -e -n "${YELLOW}Would you like to see a personalized example? (Y/N): ${NC}"
read -r response

if [[ "$response" =~ ^[Yy]$ ]]; then
    echo ""
    echo -e "${CYAN}Great! Let's calculate something together.${NC}"
    echo ""

    echo -e -n "${YELLOW}Enter an amount you're considering investing: \$${NC}"
    read -r investAmount

    echo -e -n "${YELLOW}Expected annual return rate (e.g., 5 for 5%): ${NC}"
    read -r returnRate

    echo -e -n "${YELLOW}Number of years: ${NC}"
    read -r years

    # Validate inputs and calculate
    if [[ "$investAmount" =~ ^[0-9]+\.?[0-9]*$ ]] && [[ "$returnRate" =~ ^[0-9]+\.?[0-9]*$ ]] && [[ "$years" =~ ^[0-9]+$ ]]; then
        finalAmount=$(echo "scale=2; $investAmount * e(l(1 + $returnRate/100) * $years)" | bc -l)
        totalGain=$(echo "scale=2; $finalAmount - $investAmount" | bc)
        percentReturn=$(echo "scale=1; ($totalGain / $investAmount) * 100" | bc)

        echo ""
        echo -e "${GREEN}═══ Your Projection ═══${NC}"
        echo ""
        printf "  ${WHITE}Initial Investment:  \$%.2f${NC}\n" $investAmount
        printf "  ${GREEN}After %d years:      \$%.2f${NC}\n" $years $finalAmount
        printf "  ${CYAN}Total Gain:          \$%.2f${NC}\n" $totalGain
        printf "  ${YELLOW}That's a %.1f%% total return!${NC}\n" $percentReturn
        echo ""
    else
        echo ""
        echo -e "${YELLOW}No problem - we can try that again anytime!${NC}"
    fi
fi

echo ""
sleep 1.5

# Closing message
echo -e "${CYAN}═══════════════════════════════════════════════════════════════${NC}"
echo ""
echo -e "${WHITE}Remember: AI is a tool, like a calculator or a computer.${NC}"
echo -e "${WHITE}You've already mastered many tools in your financial journey.${NC}"
echo -e "${WHITE}This is just the next one - and it's here to help, not replace.${NC}"
echo ""
echo -e "${GREEN}Your experience + AI assistance = Better financial decisions${NC}"
echo ""
echo -e "${CYAN}Thank you for giving AI a chance. Your openness to learning${NC}"
echo -e "${CYAN}new things is admirable - it's never too late to embrace${NC}"
echo -e "${CYAN}helpful technology!${NC}"
echo ""
echo -e "${CYAN}═══════════════════════════════════════════════════════════════${NC}"
echo ""
echo -e "${GRAY}Press any key to exit...${NC}"
read -n 1 -s -r

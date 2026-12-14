# Marketing Campaign Performance Tracker

campaigns = [
    {"name": "Summer Sale", "platform": "Instagram", "impressions": 10000, "clicks": 850, "conversions": 120, "cost": 2500},
    {"name": "Winter Sale", "platform": "Instagram", "impressions": 12000, "clicks": 900, "conversions": 150, "cost": 3000},
    {"name": "New Product Launch", "platform": "Instagram", "impressions": 15000, "clicks": 1100, "conversions": 180, "cost": 3500},
    {"name": "Brand Awareness", "platform": "Instagram", "impressions": 9000, "clicks": 600, "conversions": 75, "cost": 1800},
    {"name": "Festive Offer", "platform": "Instagram", "impressions": 18000, "clicks": 1400, "conversions": 220, "cost": 4000},
    {"name": "Product Promotion", "platform": "Instagram", "impressions": 11000, "clicks": 750, "conversions": 100, "cost": 2200},
    {"name": "Customer Engagement", "platform": "Instagram", "impressions": 8000, "clicks": 500, "conversions": 60, "cost": 1500},

    {"name": "Tutorial Campaign", "platform": "YouTube", "impressions": 20000, "clicks": 1200, "conversions": 200, "cost": 4500},
    {"name": "Product Review", "platform": "YouTube", "impressions": 25000, "clicks": 1500, "conversions": 250, "cost": 5000},
    {"name": "Brand Story", "platform": "YouTube", "impressions": 18000, "clicks": 900, "conversions": 130, "cost": 3500},
    {"name": "Unboxing Video", "platform": "YouTube", "impressions": 22000, "clicks": 1300, "conversions": 190, "cost": 4200},
    {"name": "Influencer Campaign", "platform": "YouTube", "impressions": 30000, "clicks": 1800, "conversions": 300, "cost": 6000},
    {"name": "Awareness Video", "platform": "YouTube", "impressions": 16000, "clicks": 700, "conversions": 80, "cost": 2800},

    {"name": "Search Ads", "platform": "Google", "impressions": 14000, "clicks": 1600, "conversions": 280, "cost": 3500},
    {"name": "Display Ads", "platform": "Google", "impressions": 20000, "clicks": 1000, "conversions": 100, "cost": 3000},
    {"name": "Shopping Ads", "platform": "Google", "impressions": 17000, "clicks": 1400, "conversions": 260, "cost": 3800},
    {"name": "Retargeting Ads", "platform": "Google", "impressions": 13000, "clicks": 1200, "conversions": 240, "cost": 3200},
    {"name": "Keyword Campaign", "platform": "Google", "impressions": 11000, "clicks": 900, "conversions": 150, "cost": 2500},
    {"name": "Local Search Ads", "platform": "Google", "impressions": 9000, "clicks": 750, "conversions": 125, "cost": 2000},
    {"name": "Performance Ads", "platform": "Google", "impressions": 24000, "clicks": 1900, "conversions": 350, "cost": 5000}
]


# Function to calculate campaign metrics
def calculate_metrics(campaign):

    impressions = campaign["impressions"]
    clicks = campaign["clicks"]
    conversions = campaign["conversions"]
    cost = campaign["cost"]

    ctr = (clicks / impressions * 100) if impressions else "N/A"
    conversion_rate = (conversions / clicks * 100) if clicks else "N/A"
    cpc = (cost / clicks) if clicks else "N/A"
    cpa = (cost / conversions) if conversions else "N/A"

    return ctr, conversion_rate, cpc, cpa


# Display campaign performance
def display_campaigns():

    print("\n========== MARKETING CAMPAIGN PERFORMANCE TRACKER ==========")

    for campaign in campaigns:

        ctr, conversion_rate, cpc, cpa = calculate_metrics(campaign)

        print("\nCampaign:", campaign["name"])
        print("Platform:", campaign["platform"])
        print("Impressions:", campaign["impressions"])
        print("Clicks:", campaign["clicks"])
        print("Conversions:", campaign["conversions"])
        print("Cost: Rs.", campaign["cost"])
        print("CTR:", f"{ctr:.2f}%" if isinstance(ctr, (int, float)) else ctr)
        print("Conversion Rate:", f"{conversion_rate:.2f}%" if isinstance(conversion_rate, (int, float)) else conversion_rate)
        print("CPC: Rs.", f"{cpc:.2f}" if isinstance(cpc, (int, float)) else cpc)
        print("CPA: Rs.", f"{cpa:.2f}" if isinstance(cpa, (int, float)) else cpa)


# Compare platform performance
def compare_platforms():

    print("\n========== PLATFORM PERFORMANCE COMPARISON ==========")

    platforms = ["Instagram", "YouTube", "Google"]

    for platform in platforms:

        platform_campaigns = [
            c for c in campaigns if c["platform"] == platform
        ]

        total_impressions = sum(c["impressions"] for c in platform_campaigns)
        total_clicks = sum(c["clicks"] for c in platform_campaigns)
        total_conversions = sum(c["conversions"] for c in platform_campaigns)
        total_cost = sum(c["cost"] for c in platform_campaigns)

        ctr = (total_clicks / total_impressions * 100) if total_impressions else "N/A"
        conversion_rate = (total_conversions / total_clicks * 100) if total_clicks else "N/A"

        print("\nPlatform:", platform)
        print("Total Impressions:", total_impressions)
        print("Total Clicks:", total_clicks)
        print("Total Conversions:", total_conversions)
        print("Total Cost: Rs.", total_cost)
        print("Average CTR:", f"{ctr:.2f}%" if isinstance(ctr, (int, float)) else ctr)
        print("Conversion Rate:", f"{conversion_rate:.2f}%" if isinstance(conversion_rate, (int, float)) else conversion_rate)


# Identify best and lowest performing campaigns
def campaign_analysis():

    print("\n========== CAMPAIGN ANALYSIS ==========")

    valid_campaigns = [
        c for c in campaigns if c["clicks"] > 0
    ]

    if not valid_campaigns:
        print("No valid campaigns available.")
        return

    best_campaign = max(
        valid_campaigns,
        key=lambda c: c["conversions"] / c["clicks"]
    )

    lowest_campaign = min(
        valid_campaigns,
        key=lambda c: c["conversions"] / c["clicks"]
    )

    print("\nBest Performing Campaign:")
    print("Name:", best_campaign["name"])
    print("Platform:", best_campaign["platform"])

    print("\nLowest Performing Campaign:")
    print("Name:", lowest_campaign["name"])
    print("Platform:", lowest_campaign["platform"])


# Data quality checks
def data_quality_check():

    print("\n========== DATA QUALITY CHECK ==========")

    for campaign in campaigns:

        issues = []

        for field in ["impressions", "clicks", "conversions", "cost"]:
            if not isinstance(campaign[field], (int, float)) or campaign[field] < 0:
                issues.append("Invalid " + field)

        if all(isinstance(campaign[field], (int, float)) and campaign[field] >= 0
               for field in ["impressions", "clicks", "conversions", "cost"]):

            if campaign["clicks"] > campaign["impressions"]:
                issues.append("Clicks exceed impressions")

            if campaign["conversions"] > campaign["clicks"]:
                issues.append("Conversions exceed clicks")

        if issues:
            print(campaign["name"], ":", ", ".join(issues))
        else:
            print(campaign["name"], ": Data is valid")


# Main function
def main():

    print("\nWelcome to Marketing Campaign Performance Tracker!")

    display_campaigns()
    compare_platforms()
    campaign_analysis()
    data_quality_check()

    print("\n========== PROJECT COMPLETED ==========")


# Run the project
if __name__ == "__main__":
    main()
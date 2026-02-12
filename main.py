"""Verify Meta Ads API connection and list accessible ad accounts."""

import sys

from meta_ads import MetaAdsClient


def main():
    client = MetaAdsClient()

    print("Connecting to Meta Ads API...\n")

    # First, check token validity
    try:
        token_info = client.debug_token()
        print("Token info:")
        print(f"  Valid:       {token_info.get('is_valid')}")
        print(f"  App ID:     {token_info.get('app_id')}")
        print(f"  Type:        {token_info.get('type')}")
        print(f"  Expires:     {token_info.get('expires_at', 'N/A')}")
        scopes = token_info.get("scopes", [])
        print(f"  Permissions: {', '.join(scopes) if scopes else 'none'}")
        print()
    except Exception as e:
        print(f"Could not debug token: {e}\n")

    # Fetch ad accounts
    try:
        accounts = client.get_ad_accounts()
    except Exception as e:
        print(f"Error fetching ad accounts: {e}")
        print("\nCommon causes:")
        print("  - Token may have expired (generate a new one in Meta Business Suite)")
        print("  - Token may lack 'ads_read' permission")
        print("  - Token may need to be a long-lived token")
        sys.exit(1)

    if not accounts:
        print("No ad accounts found for this token.")
        return

    print(f"Found {len(accounts)} ad account(s):\n")
    for account in accounts:
        print(f"  ID:       {account.get('id')}")
        print(f"  Name:     {account.get('name')}")
        print(f"  Status:   {account.get('account_status')}")
        print(f"  Currency: {account.get('currency')}")
        print(f"  Balance:  {account.get('balance')}")
        print()

        # Fetch campaigns for each account
        campaigns = client.get_campaigns(account["id"])
        if campaigns:
            print(f"  Campaigns ({len(campaigns)}):")
            for campaign in campaigns:
                print(f"    - {campaign.get('name')} [{campaign.get('status')}]")
            print()


if __name__ == "__main__":
    main()

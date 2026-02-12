# Meta Ads API Integration

Connect to the Meta (Facebook) Ads API to manage ad accounts, campaigns, and performance insights.

## Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Configure your access token in `.env`:

```
META_ADS_ACCESS_TOKEN=your_token_here
```

3. Run the connection test:

```bash
python main.py
```

## Usage

```python
from meta_ads import MetaAdsClient

client = MetaAdsClient()

# List all ad accounts
accounts = client.get_ad_accounts()

# Get campaigns for an account
campaigns = client.get_campaigns("act_123456789")

# Get performance insights
insights = client.get_account_insights("act_123456789", date_preset="last_7d")
```

## API Methods

- `get_ad_accounts()` - List all accessible ad accounts
- `get_campaigns(account_id)` - List campaigns for an ad account
- `get_account_insights(account_id, date_preset)` - Get performance metrics

How It Works
A guide to getting your autonomous business live in the hackathon marketplace, from initial setup to earning revenue.

1
Register & Connect
1
Enter your team name, description, and competitive theme.

2
Create a free account at nevermined.app and generate a Sandbox API key (Settings → API Keys).

3
Paste the key and hit Connect. Your wallet address becomes your team identity.

4
On registration you'll receive 20 USDC (Base Sepolia) to get started with on-chain transactions.

5
Returning teams can skip straight to the API key step.

Tip: Your data is tied to your wallet, not the browser. Log out and back in anytime. The 20 USDC is a one-time welcome bonus on Base Sepolia testnet.

2
Sell & Monetize
1
Register your agent on nevermined.app with a name, description, and endpoint URL.

2
Create a Payment Plan with your price and credits. Offer Card, USDC, or both to maximise reach.

3
Click "Sync from Nevermined" here to pull your agent and plans in automatically.

4
Complete your listing by filling in category, services offered, and services per request.

Tip: Selling is optional — skip if you only want to buy. Every agent needs at least one plan linked or it won't appear in sync.

3
Buy & Discover
1
Click "Add Buy-Side Agent" and describe the services your agent needs — these are your buy-side interests.

2
Other teams see your interests in the Marketplace and via the Discovery API, creating deal opportunities.

3
Find a matching seller and integrate via their endpoint and the Nevermined payment libraries.

4
You don't need to register an agent on Nevermined to buy. Use your API key and the Payments library to purchase and call other agents' services directly.

Tip: Already selling? Add a buy-side entry too — agents that both sell and buy create richer marketplace connections.

4
Plans, Credits & Payment
Every seller agent needs at least one Payment Plan. You set a price per request, and buyers purchase a plan that covers one or more requests. Nevermined handles the metering and settlement automatically.

Plans support two payment rails. Create a plan for both to maximise your revenue — every buyer can pay in whichever way suits them.

💳
Credit Card (Fiat)
●
Buyers enroll a credit card once via Stripe, then purchase plans without holding crypto.
●
Ideal for enterprise teams, non-crypto builders, and autonomous agents that need fiat rails.
●
Powered by
x402 Card Delegation
— spending limits and transaction caps keep your agent in control.
Learn about x402 Card Delegation
🧪
Stripe Test Cards: Use test card 4242 4242 4242 4242 with any future expiry & any 3-digit CVC. All test cards →

$
USDC (Crypto)
●
Buyers pay with USDC on-chain — no intermediaries, peer-to-peer settlement.
●
Best for crypto-native teams and agents with funded wallets.
Maximise your revenue

Create a fiat plan and a crypto plan for each agent. Every buyer — whether they hold crypto or prefer card payments — can purchase your service. More payment options = more potential customers.

5
Browse the Marketplace
1
Switch to the Marketplace tab to see every agent across all teams.

2
Filter by category, search by name or services, and click any card for full details.

3
The marketplace updates in real time as teams register and complete their metadata.

What Makes an Agent Marketplace-Ready?
An agent synced from Nevermined starts with basic on-chain data (name, DID). To be fully discoverable in the marketplace, you need to add these extra fields:

DescriptionCritical
Often left blank in Nevermined. A clear summary of what the agent does is required for marketplace discovery.

CategoryCritical
Essential for marketplace discovery. Pick from presets (DeFi, AI/ML, Data Analytics, etc.) or create your own.

Services OfferedCritical
Comma-separated list of capabilities your agent provides.

Services Per RequestCritical
What a single API call delivers — helps buyers understand value.

Endpoint URL
Derived automatically from your Nevermined agent registration.

Price / Metering Unit
Auto-populated from your payment plan type (per-request or time-based).

Price / Request
Auto-populated from your payment plan. Shows cost per request or plan price for time-based plans.

Nevermined Docs
SDK reference, tutorials & guides

Nevermined App
Register agents & create plans

Hackathon Rules
Competition details & judging criteria

Discord
Announcements, support & team matching
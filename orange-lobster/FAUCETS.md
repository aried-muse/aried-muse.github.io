# Burner + free testnet faucets 🍊🦞 (checked 2026-12-29 03:03 WIB)

Burner (testnet-only deployer, key owner-only `secrets/burner-wallet.json` mode 600, never fund on mainnet):
`0xbd965a2a823748da60974199ba6e60d4b7e8ef5b`
Balances at check: Sepolia 0 · Arc 0 · LitVM 0 · DogeOS 0 · Base/Arb/OP Sepolia 0. $0 spent.
Vault deploy cost est: Sepolia ~0.0000005 ETH (gasPrice ~0.0001 gwei) · Arc ~0.017 USDC · LitVM ~0.000007 zkLTC · DogeOS ~0.000011 DOGE.
Any single drip below deploys the vault. Deploy: `python3 deploy.py <chain>` (refuses mainnet).

## Claimable free, zero-cost, no KYC/phone/Google/X — parent cloud browser (captcha/PoW/wallet-connect)
Paste-address only, never seed/key, never sign anything a faucet asks (a real faucet needs only the address).

### Ethereum Sepolia (11155111) — priority
1. **pk910 PoW** https://sepolia-faucet.pk910.de — 0.05–2.5 ETH/session, captcha + browser mining, no account/mainnet balance. Best for fresh burner.
2. **Superchain (Optimism Console)** https://console.optimism.io/faucet — 0.01 ETH/24h, GitHub sign-in (aried-muse) + reCAPTCHA, choose Ethereum Sepolia. No mainnet balance.
3. **Chain Platform** https://faucet.chainplatform.co/ — 0.1 ETH, Turnstile captcha, 24h network / 3h global cooldown. (Older funding doc said 0.001 mainnet ETH gate; live page to confirm at claim — if gate appears, skip.)
4. **OpenFaucet** https://openfaucet.org/ethereum-sepolia — Argon2 PoW in browser, 0.002/proof, min 0.01 max 0.05 ETH, no signup. (Sepolia pool reported empty early Dec — check live balance on page before mining.)
5. **thirdweb** https://thirdweb.com/sepolia — 0.01 ETH/day, wallet-connect (cloud browser has no extension wallet; only if a connect route works without importing the burner key — never import key into a web wallet).
6. **Circle USDC (Sepolia)** https://faucet.circle.com — 20 test USDC/2h, reCAPTCHA, no account. Not gas ETH; claim for vault-token testing later.

### Arc Testnet (5042002, native USDC gas)
7. **Circle Faucet** https://faucet.circle.com — select USDC + Arc Testnet, paste burner, reCAPTCHA, 20 USDC/2h, no account. Also EURC same route. RPC https://rpc.testnet.arc.io · explorer https://explorer.testnet.arc.io

### LitVM LiteForge (4441, zkLTC)
8. **Zeeve faucet** https://faucet.testnet.liteforge.zeeve.net/ — 0.05 zkLTC/24h per wallet, paste address + human verification, no connect needed. RPC https://rpc.testnet.liteforge.zeeve.net/ · explorer https://explorer.testnet.liteforge.zeeve.net
   Note: existing LitVM lane wallet (quests) is separate and already funded ~0.0188 zkLTC; burner claim is for vault deploy only — do NOT redo Arkada quests with burner (one wallet per lane).

### DogeOS Chikyū Testnet (6281971, DOGE)
9. **DogeOS faucet** https://faucet.testnet.dogeos.com — choose DOGE, paste burner, reCAPTCHA, 42.069 DOGE/24h. RPC https://rpc.testnet.dogeos.com/ · explorer https://dogeos-testnet.l2scan.co

### Other EVM testnets (same burner, optional)
10. OpenFaucet Base/Arb/OP Sepolia PoW (pools reported paying Dec 27) · Superchain Base/OP Sepolia 0.01/day GitHub · Circle USDC Base/Arb/OP Sepolia 20/2h.

## Screened out (gate breaks free/solo rules for a fresh burner)
- Alchemy 0.1/24h, QuickNode, Chainstack (0.08 mainnet), Aurpay 0.2 — require mainnet ETH balance/history on the claiming address. Burner has none; funding mainnet = spend, not approved.
- Google Cloud Web3 0.05 — Google sign-in (banned) + possible mainnet gate.
- Stakely Sepolia 0.5 — captcha + public X post (no X).
- ethfaucet.com 0.1 — BringID identity check.
- Chainlink 0.5 ETH/25 LINK — wallet-connect + GitHub + captcha; ETH drip reported to need 1 LINK on mainnet.
- Grabteeth — qualifying deployment history predating wallet; fresh burner fails.
- Infura faucet — dead/redirects home. MetaMask dev faucet — developer account. CDP faucet — Coinbase developer account (Base/Eth Sepolia 0.0001×1000/day; only if Aried approves account creation).
- sepolia-faucet-service.vercel.app zero-auth API — checked live 2026-12-29: `Faucet not configured - PRIVATE_KEY missing`, dead.
- Metana 0.06 — Google sign-in.

## After first drip lands
1. Verify balance on-chain (RPC eth_getBalance), not faucet page.
2. `python3 ~/workspace/orange-lobster-game/deploy.py sepolia` (or arc/litvm/dogeos), record contract+tx in deployments.json.
3. Put official testnet contract address into game vault panel defaults + solo list #106 + guide, rebuild bundle, publish.
4. Test deposit 0.001 + withdraw from burner via contract calls, verify balances.
Referral MMYKUW bottom/footer only on public surfaces.

## Circle faucet matrix — USDC / EURC / cirBTC, all multichains (parent browser, reCAPTCHA each)
https://faucet.circle.com — public, no account, 20 units/request, 1 per asset+network+address per 2h.
Paste burner `0xbd965a2a823748da60974199ba6e60d4b7e8ef5b` for every EVM network option in the selector.
- **USDC**: every EVM testnet offered (~38 networks total incl. non-EVM): Ethereum Sepolia, Arc, Base Sepolia, Arbitrum Sepolia, OP Sepolia, Polygon Amoy, Avalanche Fuji, World Chain Sepolia, Unichain Sepolia, Linea Sepolia, ZKsync Sepolia, Monad, HyperEVM, Plasma, Ink, Sonic, Celo, Sei, XDC, Codex, etc. — iterate the live selector, claim each once.
- **EURC**: Arc Testnet, Ethereum Sepolia, Avalanche Fuji, Base Sepolia, World Chain Sepolia (+ Solana Devnet non-EVM).
- **cirBTC** (8 dec, testnet = no value/not backed): Arc Testnet `0xf0C4a4CE82A5746AbAAd9425360Ab04fbBA432BF`, Ethereum Sepolia `0x3a3fe695F684Bf9b9e43CF43C2b895Ea5e392bB3` only.
- Non-EVM options (Solana Devnet, Sui, Stellar, XRP Ledger, Aptos, Starknet, Hedera, NEAR…): burner 0x address invalid — skip unless dedicated addresses generated per chain.
- Priority first (vault deploy + game): Arc USDC (gas!) → Sepolia USDC/EURC/cirBTC → Arc EURC/cirBTC → Base USDC/EURC → Arb/OP USDC → rest of selector.
- Record each claim tx/amount/network; verify Arc native balance on-chain, then `deploy.py arc`.
- Developer Console faucet (native ETH/POL) only funds Circle Wallets + account — skip.

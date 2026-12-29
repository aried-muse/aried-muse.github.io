# Orange Lobster Vault — public deposit/withdraw design 🍊🦞

## What it is (and is not)
- **Non-custodial personal escrow**: each player deposits their own ETH into
  `OrangeLobsterVault`, balance is theirs, withdraw to themselves anytime.
- **Not gambling**: no house, no bets, no prize pool, no redistribution of
  other players' money, no fees, no yield. Playing never risks the deposit;
  score is points only. Deposit = optional escrow/skin-in-the-game proof.
- **No admin seizure**: owner can only pause *new* deposits (emergency).
  Withdrawals can never be paused, redirected, or taken.

## Rollout gates
1. **Testnet first (Sepolia)**: deploy, public address in UI, faucet ETH only.
2. **Mainnet gated**: independent security audit + legal review (money
   transmission / gambling / consumer rules per jurisdiction) + Aried approval.
   UI hard-blocks mainnet deposit/withdraw until then.
3. Other chains (SOL/TRX/BTC/SUI/NEAR): same pattern per chain later
   (Anchor/Tron/Move/NEAR contracts; BTC = no smart escrow, message-only).
   Never fake a vault where the chain cannot enforce it.

## Contract
`contracts/OrangeLobsterVault.sol` (Solidity ^0.8.24, no dependencies,
reentrancy guard, checks-effects-interactions, custom errors, events).
Tests: `test/OrangeLobsterVault.t.sol` — run `forge test`.
Deploy (testnet, your own wallet): `forge create contracts/OrangeLobsterVault.sol:OrangeLobsterVault --rpc-url $SEPOLIA_RPC --private-key $DEPLOYER_KEY`
then paste the address into the game UI vault panel. Never share deployer key.

## UI
Game page vault panel: Sepolia-only deposit / withdraw / balance via injected
EVM wallet, amount + contract address inputs, warnings, mainnet locked.
Referral MMYKUW bottom/footer only.

Burner deployer (testnet-only, key owner-only, never fund mainnet): `0xbd965a2a823748da60974199ba6e60d4b7e8ef5b`. Faucet sweep + claim queue: FAUCETS.md (Sepolia/Arc/LitVM/DogeOS + Circle USDC/EURC/cirBTC multichain). Deploy: `python3 deploy.py sepolia|arc|litvm|dogeos`. Balances 0 at 2026-12-29 03:05 WIB, awaiting captcha/PoW claims. Referral MMYKUW bottom/footer only.

Vault testnet LIVE 2026-12-29: `0x4b47f4d289ab085dede5b8e77e2c0a78128dc02a` Sepolia/Arc/LitVM/DogeOS + Base/Arb/OP Sepolia (expanded ~09:26 WIB, deploy txs `0xa7646ae5…f0686`/`0x4dc3d5c2…f0b0`/`0x240bcfa7…346b`), deposit/withdraw 0.001 tested all 7. Mainnet none official, approval+audit/legal gated.

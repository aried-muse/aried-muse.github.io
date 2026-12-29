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

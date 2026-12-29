// SPDX-License-Identifier: MIT
pragma solidity ^0.6.12; // testnet artifact; mainnet: bump to ^0.8.24 (drop constructor visibility) + audit

/// @title OrangeLobsterVault — non-custodial personal escrow for playing
/// @notice Deposit your own ETH, withdraw your own ETH anytime. That is all.
/// @dev NO house, NO gambling, NO prize pool, NO redistribution, NO fees,
///      NO yield, NO admin withdrawal. Owner can only pause NEW deposits
///      (emergency); withdrawals can never be paused or seized.
///      Testnet first. Mainnet only after independent audit + legal review.
contract OrangeLobsterVault {
    mapping(address => uint256) public balances;
    uint256 public totalDeposited;
    address public immutable owner;
    bool public depositsPaused;
    uint256 private _lock;

    event Deposited(address indexed user, uint256 amount, uint256 newBalance);
    event Withdrawn(address indexed user, uint256 amount, uint256 newBalance);
    event DepositsPaused(bool paused);

    modifier nonReentrant() {
        require(_lock == 0, "reentrant");
        _lock = 1;
        _;
        _lock = 0;
    }

    constructor() public {
        owner = msg.sender;
    }

    /// @notice Deposit ETH into your own vault balance. Refundable anytime.
    function deposit() external payable nonReentrant {
        require(!depositsPaused, "deposits paused");
        require(msg.value > 0, "zero amount");
        uint256 newBal = balances[msg.sender] + msg.value;
        require(newBal >= balances[msg.sender], "overflow");
        balances[msg.sender] = newBal;
        totalDeposited += msg.value;
        emit Deposited(msg.sender, msg.value, balances[msg.sender]);
    }

    receive() external payable {
        // Plain sends are treated as deposits to the sender's own balance.
        require(!depositsPaused, "deposits paused");
        require(msg.value > 0, "zero amount");
        uint256 newBal = balances[msg.sender] + msg.value;
        require(newBal >= balances[msg.sender], "overflow");
        balances[msg.sender] = newBal;
        totalDeposited += msg.value;
        emit Deposited(msg.sender, msg.value, balances[msg.sender]);
    }

    /// @notice Withdraw up to your own balance, to yourself only. Always open.
    function withdraw(uint256 amount) external nonReentrant {
        require(amount > 0, "zero amount");
        uint256 bal = balances[msg.sender];
        require(amount <= bal, "insufficient balance");
        balances[msg.sender] = bal - amount; // effects before interaction
        totalDeposited -= amount;
        (bool ok, ) = msg.sender.call{value: amount}("");
        require(ok, "transfer failed");
        emit Withdrawn(msg.sender, amount, balances[msg.sender]);
    }

    function withdrawAll() external nonReentrant {
        uint256 bal = balances[msg.sender];
        require(bal > 0, "zero amount");
        balances[msg.sender] = 0;
        totalDeposited -= bal;
        (bool ok, ) = msg.sender.call{value: bal}("");
        require(ok, "transfer failed");
        emit Withdrawn(msg.sender, bal, 0);
    }

    /// @notice Emergency brake for NEW deposits only. Cannot touch balances.
    function setDepositsPaused(bool paused) external {
        require(msg.sender == owner, "not owner");
        depositsPaused = paused;
        emit DepositsPaused(paused);
    }
}

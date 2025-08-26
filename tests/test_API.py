import pytest
import asyncio


@pytest.mark.asyncio
async def test_deposit_increases_balance(async_client, wallet):
    response = await async_client.post(
        f"/api/v1/wallets/{wallet.id}/operation",
        json={"operation_type": "DEPOSIT", "amount": 1000},
    )
    assert response.status_code == 200
    assert response.json()["balance"] == "2000.00"


@pytest.mark.asyncio
async def test_withdraw_decreases_balance(async_client, wallet):
    response = await async_client.post(
        f"/api/v1/wallets/{wallet.id}/operation",
        json={"operation_type": "WITHDRAW", "amount": 200},
    )
    assert response.status_code == 200
    assert response.json()["balance"] == "800.00"


@pytest.mark.asyncio
async def test_withdraw_fails_on_insufficient_funds(async_client, wallet):
    response = await async_client.post(
        f"/api/v1/wallets/{wallet.id}/operation",
        json={"operation_type": "WITHDRAW", "amount": 1100},
    )
    assert response.status_code == 402
    assert "Insufficient funds" in response.text


@pytest.mark.asyncio
async def test_get_wallet_balance(async_client, wallet):
    response = await async_client.get(f"/api/v1/wallets/{wallet.id}")
    assert response.status_code == 200
    assert response.json()["balance"] == "1000.00"


@pytest.mark.asyncio
async def test_concurrent_deposit_withdraw(async_client, wallet):
    deposit_data = {"operation_type": "DEPOSIT", "amount": 500}
    withdraw_data = {"operation_type": "WITHDRAW", "amount": 300}

    async def deposit():
        response = await async_client.post(
            f"/api/v1/wallets/{wallet.id}/operation", json=deposit_data
        )
        assert response.status_code == 200

    async def withdraw():
        response = await async_client.post(
            f"/api/v1/wallets/{wallet.id}/operation", json=withdraw_data
        )
        assert response.status_code == 200

    await asyncio.gather(deposit(), withdraw())

    response = await async_client.get(f"/api/v1/wallets/{wallet.id}")
    assert response.status_code == 200

    assert response.json()["balance"] == "1200.00"

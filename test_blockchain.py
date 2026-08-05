from src.blockchain import Block, Blockchain


def test_block_hash_is_deterministic():
    b1 = Block(0, 1000, {"sender": "A", "receiver": "B", "amount": 10}, "0")
    b2 = Block(0, 1000, {"sender": "A", "receiver": "B", "amount": 10}, "0")
    assert b1.calculate_hash() == b2.calculate_hash()


def test_block_hash_changes_with_data():
    b1 = Block(0, 1000, {"sender": "A", "receiver": "B", "amount": 10}, "0")
    b2 = Block(0, 1000, {"sender": "A", "receiver": "B", "amount": 99}, "0")
    assert b1.calculate_hash() != b2.calculate_hash()


def test_mine_produces_hash_with_required_prefix():
    b = Block(0, 1000, {"sender": "A", "receiver": "B", "amount": 10}, "0")
    b.mine(2)
    assert b.hash.startswith("00")
    assert b.hash == b.calculate_hash()


def test_genesis_block_created_on_init():
    bc = Blockchain()
    assert len(bc.chain) == 1
    assert bc.chain[0].index == 0
    assert bc.chain[0].previous_hash == "0"


def test_add_block_appends_and_links_hash():
    bc = Blockchain(difficulty=1)
    bc.add_block({"sender": "A", "receiver": "B", "amount": 5})
    assert len(bc.chain) == 2
    assert bc.chain[1].previous_hash == bc.chain[0].hash
    assert bc.chain[1].hash.startswith("0")


def test_five_blocks_can_be_added():
    bc = Blockchain(difficulty=1)
    for i in range(5):
        bc.add_block({"sender": "A", "receiver": "B", "amount": i})
    assert len(bc.chain) == 6


def test_chain_is_valid_before_tampering():
    bc = Blockchain(difficulty=1)
    for i in range(5):
        bc.add_block({"sender": "A", "receiver": "B", "amount": i})
    assert bc.is_valid() is True


def test_chain_is_invalid_after_tampering():
    bc = Blockchain(difficulty=1)
    for i in range(5):
        bc.add_block({"sender": "A", "receiver": "B", "amount": i})
    bc.chain[2].data = {"sender": "A", "receiver": "B", "amount": 9999}
    assert bc.is_valid() is False


if __name__ == "__main__":
    test_block_hash_is_deterministic()
    test_block_hash_changes_with_data()
    test_mine_produces_hash_with_required_prefix()
    test_genesis_block_created_on_init()
    test_add_block_appends_and_links_hash()
    test_five_blocks_can_be_added()
    test_chain_is_valid_before_tampering()
    test_chain_is_invalid_after_tampering()
    print("All tests passed")

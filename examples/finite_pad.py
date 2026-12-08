"""Exact finite correctness and secrecy checks, not an encryption utility."""


def mask_message(message, pad):
    return message ^ pad


def recover_message(ciphertext, pad):
    return ciphertext ^ pad


def check():
    pairs = 0
    for n in range(1, 9):
        domain = range(1 << n)
        # For each fixed message, count ciphertexts over every equally likely pad.
        # Use a fresh independent uniform pad for each encryption in the model.
        for message in domain:
            counts = [0] * len(domain)
            for pad in domain:
                ciphertext = mask_message(message, pad)
                assert recover_message(ciphertext, pad) == message
                counts[ciphertext] += 1
                pairs += 1
            assert counts == [1] * len(domain)
    assert pairs == 87380
    print("Verified 87,380 round trips and exact uniform ciphertext histograms.")


if __name__ == "__main__":
    check()

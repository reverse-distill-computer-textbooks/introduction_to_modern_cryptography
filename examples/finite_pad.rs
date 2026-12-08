//! Tiny exact model only. Does not generate real keys or protect data.

fn mask_message(message: usize, pad: usize) -> usize {
    message ^ pad
}

fn recover_message(ciphertext: usize, pad: usize) -> usize {
    ciphertext ^ pad
}

fn main() {
    let mut pairs = 0;
    for n in 1..=8 {
        let size = 1 << n;
        for message in 0..size {
            let mut counts = vec![0; size];
            for pad in 0..size {
                let ciphertext = mask_message(message, pad);
                assert_eq!(recover_message(ciphertext, pad), message);
                counts[ciphertext] += 1;
                pairs += 1;
            }
            assert!(counts.iter().all(|&count| count == 1));
        }
    }
    assert_eq!(pairs, 87_380);
    println!("Verified 87,380 round trips and exact uniform ciphertext histograms.");
}

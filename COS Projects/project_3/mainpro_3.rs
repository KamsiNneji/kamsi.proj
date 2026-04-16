use std::io;

fn main() {
    println!("Book Order System");

    println!("\n1. Rust for Beginners");
    println!("\n2. AI Basics");
    println!("\n3. Data Structure in Rust");
    println!("\n4. Networking Essentials");

    price_R = 15_000;
    price_A = 12_500;
    price_D = 20_000;
    price_N = 18_000;

    println!("\nBook code:");
    Let mut book_code = String::new();
        io::stdin().read_line(&mut book_code).expect("Failed to read input");
        println!("Invalid input for name.")
    
    println!("\nQuantity:");
    Let mut quantity = String::new();
        io::stdin().read_line(&mut quantity).expect("Failed to read input");
    Let quantity:i32 = quantity.trim().parse().expect("Failed to read input");
    if quantity <= 0 {
        println!("Invalid input for quantity of books.")
    }

    if book_code == "R" && quantity => 3 {
        total_amount = price_R * quantity * 0.1;
    }
    else if book_code == "R" && quantity < 3 {
        total_amount = price_R * quantity;
    }
    
    if book_code == "A" && quantity => 3 {
        total_amount = price_A * quantity * 0.1;
    }
    else if book_code == "A" && quantity < 3 {
        total_amount = price_A * quantity;
    }
    
    if book_code == "D" && quantity => 3 {
        total_amount = price_D * quantity * 0.1;
    }
    else if book_code == "D" && quantity < 3 {
        total_amount = price_D * quantity;
    }

    if book_code == "N" && quantity => 3 {
        total_amount = price_N * quantity * 0.1;
    }
    else if book_code == "N" && quantity < 3 {
        total_amount = price_N * quantity;
    }

    println!("Your total amount is {}", total_amount);
}
use std::io;

fn main() {
    println!("Employee Salary Calculation System");

    println!("\nEmployee Full Name: ");
    Let mut employee_name = String::new();
        io::stdin().read_line(&mut employee_name).expect("Failed to read input");
        println!("Invalid input for name.")
    
    println!("\nHours worked");
    Let mut hourly_rate = String::new();
        io::stdin().read_line(&mut hourly_rate).expect("Failed to read input");
    Let hourly_rate:i32 = hourly_rate.trim().parse().expect("Failed to read input");
    if hourly_rate <= 0 {
        println!("Invalid input for hours worked.")
    }
    
    if hourly_rate <= 40 {
       gross_pay = 3_000.00;
       println!("Your gross pay is {}", gross_pay);

    } 
    else if hourly_rate => 45 {
        gross_pay = 4_500.00;
        println!("Your gross pay is {}", gross_pay);
    }

    if gross_pay > 100_000.00 {
        new_gross_pay = gross_pay - 2_000.00;
        println!("Gross pay after tax deduction is {}", new_gross_pay);
    }

}